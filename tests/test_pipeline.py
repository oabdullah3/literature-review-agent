import json

import httpx
import pytest
from conftest import block, feed, good_reply, make_paper, verdicts

from litreview.arxiv import Arxiv
from litreview.checks import sentences
from litreview.config import Limits
from litreview.models import Draft
from litreview.pipeline import run
from litreview.render import render
from litreview.steps import fill, review, screen


def test_full_run(request_, llm, arxiv):
    result = run(request_, llm, arxiv)
    assert result.status == "passed"
    assert result.included == ["2609.00001", "2609.00002"]
    assert result.decisions["2609.00003"].decision == "exclude"
    assert [s.id for s in result.path.steps] == result.included
    text = render(result)
    assert "3 papers found, 3 screened: 2 included, 0 borderline, 1 excluded" in text
    assert "([2609.00001](https://arxiv.org/abs/2609.00001v1))" in text
    record = result.record()
    assert len(record.candidates) == 3 and record.tokens == 15 * sum(
        u["calls"] for u in result.usage.values()
    )


def test_skipped_and_invented_papers(model, llm, plan):
    papers = [make_paper(n) for n in range(1, 26)]

    def forgetful(prompt, call):
        reply = good_reply("screen", prompt)
        if len(reply["decisions"]) > 1:
            reply["decisions"][0]["id"] = "2609.99999"  # invents one paper and so skips another
        return reply

    model.overrides["screen"] = forgetful
    decisions, missing = screen(llm, "topic", plan, papers)
    assert set(decisions) == {p.id for p in papers} and missing == []
    assert len(model.prompts["screen"]) == 5  # 3 batches, then the 3 skipped papers, then the last one


def test_papers_the_model_never_judges_are_reported(model, request_, llm, arxiv):
    model.overrides["screen"] = lambda prompt, call: {
        "decisions": [d for d in good_reply("screen", prompt)["decisions"] if d["id"] != "2609.00002"] or [{}]
    }
    result = run(request_, llm, arxiv)
    assert result.unscreened == ["2609.00002"]
    assert "Not screened" in render(result)


def test_only_flagged_sections_are_rewritten(model, request_, llm, arxiv):
    def writer(prompt, call):
        reply = good_reply("write", prompt)
        for item in reply["summaries"]:
            item["summary"] += (
                f" Call {call}." if call != 1 else (" It gained 99%." if item["id"].endswith("1") else "")
            )
        if call == 2:  # tries to change a section nobody complained about
            reply["summaries"].append({"id": "2609.00002", "summary": "hijacked"})
        return reply

    model.overrides["write"] = writer
    papers = [make_paper(1, abstract="Uses 2 models."), make_paper(2)]
    source = Arxiv(
        httpx.MockTransport(lambda r: httpx.Response(200, text=feed(papers))), sleep=lambda s: None
    )
    result = run(request_, llm, source)
    assert result.status == "passed"
    assert result.rounds[0].issues[0].problem == "the number 99 is not in the abstract"
    assert result.rounds[1].targets == ["2609.00001"]
    assert result.draft.summaries["2609.00002"] == "Summary of 2609.00002."


def test_open_problems_make_the_review_provisional(model, request_, llm, arxiv):
    model.overrides["review"] = lambda prompt, call: verdicts(prompt, wrong="Summary of 2609.00001")
    result = run(request_, llm, arxiv, limits=Limits(rounds=2))
    text = render(result)
    assert result.status == "provisional" and len(result.rounds) == 2
    assert (
        "**Provisional.**" in text
        and "2609.00001: The abstract does not support this. It says: less than that" in text
    )


def test_every_sentence_needs_a_usable_verdict(model, llm, papers):
    def careless(prompt, call):
        reply = verdicts(prompt, wrong="Second")
        if call == 1:
            reply["verdicts"][0]["verdict"] = "maybe"  # not a verdict
            reply["verdicts"][1]["source"] = ""  # no reason given
            reply["verdicts"].append({"n": 99, "source": "x", "verdict": "unsupported"})  # no such sentence
        return reply

    model.overrides["review"] = careless
    draft = Draft(summaries={"2609.00001": "First one. Second one. Third one."})
    checked = review(llm, "topic", papers, draft, ["2609.00001"])
    assert [i.quote for i in checked.issues] == ["Second one."]
    assert "less than that" in checked.issues[0].problem and checked.issues[0].fix == "soften"
    assert (checked.judged, checked.unjudged) == (3, [])
    assert "Sentences to judge: 1, 2" in model.prompts["review"][1]


def test_sentences_the_reviewer_keeps_skipping_make_the_review_provisional(model, request_, llm, arxiv):
    def skips(prompt, call):
        reply = verdicts(prompt)
        reply["verdicts"] = [v for v in reply["verdicts"] if v["n"] != 1]
        return reply

    model.overrides["review"] = skips
    result = run(request_, llm, arxiv)
    assert result.status == "provisional" and result.rounds[0].unjudged
    assert "no usable verdict on" in render(result)


def test_a_paragraph_is_checked_against_only_the_papers_it_cites(model, llm, papers):
    draft = Draft(synthesis="One [2609.00001].\n\nTwo [2609.00002v1]. Three.\n\nNo citation.")
    review(llm, "topic", papers, draft, ["synthesis"])
    seen = sorted([p["id"] for p in block(prompt, "Papers:")] for prompt in model.prompts["review"])
    assert seen == [["2609.00001"], ["2609.00001", "2609.00002", "2609.00003"], ["2609.00002"]]


def test_approved_sentences_are_not_judged_again(model, request_, llm, arxiv):
    """Otherwise a changed mind about good text could keep a review from ever passing."""

    def writer(prompt, call):
        reply = good_reply("write", prompt)
        for item in reply["summaries"]:
            item["summary"] = "Good part. " + ("Bad part." if call == 1 else "Fixed part.")
        return reply

    model.overrides["write"] = writer
    model.overrides["review"] = lambda prompt, call: verdicts(prompt, wrong="Bad")
    result = run(request_, llm, arxiv)
    assert result.status == "passed" and len(result.rounds) == 2
    assert result.rounds[1].judged == 2  # one new sentence in each of two summaries
    assert "Good part." in model.prompts["review"][-1]  # still shown for context


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Loss fell by 0.5 points. It rose later.", ["Loss fell by 0.5 points.", "It rose later."]),
        ("Lee et al. Found it, e.g. BERT. [2609.00001] agrees.", 2),
        ("It works (mostly.) Then it stops! Why?", 3),
        ("", []),
    ],
)
def test_sentences(text, expected):
    found = sentences(text)
    assert (found if isinstance(expected, list) else len(found)) == expected


def counted(*totals):
    """An arXiv that reports these totals in turn."""
    queue = list(totals)
    seen = []

    def answer(request):
        seen.append(request.url.params["search_query"])
        total = queue.pop(0)
        return httpx.Response(200, text=feed([make_paper(1)] if total else [], total))

    return Arxiv(httpx.MockTransport(answer), sleep=lambda s: None), seen


def test_a_search_that_matches_too_much_is_rewritten(model, request_, llm):
    def planner(prompt, call):
        plan = {**good_reply("plan", prompt), "include": [f"rule {call}"]}
        plan["queries"] = [{"all_of": [["LLM"]] if call == 1 else [["LLM"], ["school"]]}]
        return plan

    model.overrides["plan"] = planner
    source, seen = counted(3000, 1)
    result = run(request_, llm, source)
    assert [c.totals for c in result.plan_checks] == [[3000], [1]]
    assert '"matches": 3000' in model.prompts["plan"][1]
    assert result.plan.queries[0].all_of == [["LLM"], ["school"]]
    assert result.plan.include == ["rule 1"]  # only the searches change
    assert len(seen) == 2  # the page read for counting is used for the search too
    assert "Incomplete search" not in render(result)


def test_the_best_plan_is_used_and_the_problem_shown_first(model, request_, llm):
    totals = {"one": 900, "two": 350, "three": 5000}

    def planner(prompt, call):
        return {**good_reply("plan", prompt), "queries": [{"all_of": [[list(totals)[call - 1]]]}]}

    def answer(request):
        [total] = [n for word, n in totals.items() if f'"{word}"' in request.url.params["search_query"]]
        return httpx.Response(200, text=feed([make_paper(1)], total))

    model.overrides["plan"] = planner
    source = Arxiv(httpx.MockTransport(answer), sleep=lambda s: None)
    result = run(request_, llm, source)
    assert [c.totals for c in result.plan_checks] == [[900], [350], [5000]]
    assert result.plan.queries[0].all_of == [["two"]] and result.searches[0].total == 350
    assert render(result).index("**Incomplete search.**") < render(result).index("## Papers")


def test_a_plan_that_finds_nothing_is_tried_again(model, request_, llm):
    source, _ = counted(0, 0, 0)
    result = run(request_, llm, source)
    assert result.status == "empty" and len(result.plan_checks) == 3
    assert "None of the queries matches any paper" in model.prompts["plan"][1]


def test_a_plan_given_by_the_user_is_not_changed(model, request_, llm, arxiv, plan):
    result = run(request_, llm, arxiv, plan)
    assert result.plan == plan and "plan" not in model.prompts


def test_papers_over_the_limit_are_listed_by_theme(request_, llm, arxiv):
    text = render(run(request_, llm, arxiv, limits=Limits(summarised=1)))
    listed = text[text.index("## Also relevant") : text.index("## Coverage")]
    assert "**Data**" in listed
    assert "- [Faster training](https://arxiv.org/abs/2609.00002v1): main contribution" in listed


def test_unusable_reviewer_means_provisional(model, request_, llm, arxiv):
    model.overrides["review"] = lambda prompt, call: "I think it is fine."
    result = run(request_, llm, arxiv)
    assert result.status == "provisional" and "only checked by code" in render(result)


def test_nothing_relevant(model, request_, llm):
    papers = [make_paper(1, "Bitcoin")]
    source = Arxiv(
        httpx.MockTransport(lambda r: httpx.Response(200, text=feed(papers))), sleep=lambda s: None
    )
    result = run(request_, llm, source)
    assert result.status == "empty" and "write" not in model.prompts
    assert "No paper in this date range" in render(result)


def test_most_relevant_papers_are_summarised_first(model, request_, llm, arxiv):
    def scored(prompt, call):
        reply = good_reply("screen", prompt)
        reply["decisions"][1]["relevance"] = 5
        return reply

    model.overrides["screen"] = scored
    result = run(request_, llm, arxiv, limits=Limits(summarised=1))
    assert result.included == ["2609.00002"] and result.not_summarised == ["2609.00001"]


def test_reading_path_with_a_missing_paper_is_left_out(model, request_, llm, arxiv):
    def short(prompt, call):
        reply = good_reply("path", prompt)
        reply["steps"].pop()
        return reply

    model.overrides["path"] = short
    result = run(request_, llm, arxiv)
    assert result.path is None and "valid reading path" in result.warnings[0]


def test_text_inside_a_value_is_never_treated_as_a_slot():
    assert fill("{{a}} {{b}}", a="{{b}}", b="2") == "{{b}} 2"


@pytest.mark.parametrize("name", ["Papers:"])
def test_papers_reach_the_model_complete(model, request_, llm, arxiv, papers, name):
    run(request_, llm, arxiv)
    sent = block(model.prompts["screen"][0], name)
    assert json.dumps(sent[0]["abstract"]) == json.dumps(papers[0].abstract)
