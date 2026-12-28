import json

import httpx
import pytest
from conftest import block, feed, good_reply, make_paper

from litreview.arxiv import Arxiv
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
    model.overrides["review"] = lambda prompt, call: {"issues": []}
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
    model.overrides["review"] = lambda prompt, call: {
        "issues": [{"target": "2609.00001", "quote": "Summary of", "problem": "overstated", "fix": "soften"}]
    }
    result = run(request_, llm, arxiv, limits=Limits(rounds=2))
    text = render(result)
    assert result.status == "provisional" and len(result.rounds) == 2
    assert "**Provisional.**" in text and "2609.00001: overstated" in text


def test_reviewer_complaints_must_quote_the_draft(model, llm, papers):
    model.overrides["review"] = lambda prompt, call: {
        "issues": [
            {"target": "2609.00001", "quote": "“Fast”  result", "problem": "real", "fix": "x"},
            {"target": "2609.00001", "quote": "never written", "problem": "invented", "fix": "x"},
            {"target": "2609.77777", "quote": "fast", "problem": "wrong target", "fix": "x"},
            {"target": "2609.00001", "quote": "fast", "problem": "No issue here.", "verdict": "fine"},
            {"target": "2609.00001", "quote": "fast", "problem": "wording", "verdict": "Minor", "fix": "x"},
        ]
    }
    draft = Draft(summaries={"2609.00001": 'A "fast" result.'})
    wrong, minor, dropped = review(llm, "topic", papers, draft, ["2609.00001"])
    assert [i.problem for i in wrong] == ["real"] and [i.problem for i in minor] == ["wording"]
    assert dropped == 3


def test_minor_points_are_listed_but_do_not_block(model, request_, llm, arxiv):
    """The first live run ended as provisional over a complaint that said "No issue here"."""

    def reviewer(prompt, call):
        def point(target, problem, verdict):
            return {"target": target, "quote": "0000", "problem": problem, "verdict": verdict, "fix": "x"}

        if call == 1:
            return {"issues": [point("2609.00001", "old", "minor"), point("2609.00001", "bad", "wrong")]}
        return {"issues": [point("2609.00001", "new", "minor"), point("2609.00001", "No issue", "fine")]}

    model.overrides["review"] = reviewer
    result = run(request_, llm, arxiv)
    text = render(result)
    assert result.status == "passed" and len(result.rounds) == 2
    assert "Minor wording points" in text and "2609.00001: new" in text
    assert "old" not in text and "No issue" not in text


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
