"""The Dify Code nodes must agree with the Python pipeline, and the generated files must be consistent."""

import json
import re
import sys
from pathlib import Path

import pytest
import yaml
from conftest import feed, good_plan, make_paper

from litreview.arxiv import build_query
from litreview.checks import check_draft
from litreview.models import SYNTHESIS, Draft, Query

DIFY = Path(__file__).parents[1] / "dify"
sys.path.insert(0, str(DIFY))
import build  # noqa: E402

APPS = {"native": build.native, "frontend": build.frontend}
WINDOW = {"date_from": "2026-08-31", "date_to": "2026-09-04"}


def node(name):
    """Load a node exactly as Dify gets it: one self-contained source text."""
    space: dict = {}
    exec(build.code_source(name), space)
    return space["main"]


def brief(papers):
    return json.dumps([{"id": p.id, "title": p.title, "abstract": p.abstract} for p in papers])


@pytest.mark.parametrize("name", APPS)
def test_generated_file_is_up_to_date(name):
    saved = (DIFY / f"{name}.yml").read_text(encoding="utf-8")
    assert saved == build.to_yaml(APPS[name]()), "run: uv run python dify/build.py"
    assert yaml.safe_load(saved)["version"] == "0.7.0"


@pytest.mark.parametrize("name", APPS)
def test_every_reference_points_to_a_real_output(name):
    document = APPS[name]().document()["workflow"]
    known = {("sys", "query")} | {("env", v["name"]) for v in document["environment_variables"]}
    fixed = {
        "llm": ["text"],
        "http-request": ["body", "status_code", "headers"],
        "iteration": ["output", "item", "index"],
    }
    for item in document["graph"]["nodes"]:
        data = item["data"]
        names = fixed.get(data["type"], [])
        names = names + list(data.get("outputs", {})) + [v["label"] for v in data.get("loop_variables", [])]
        names += [v["variable"] for v in data["variables"]] if data["type"] == "start" else []
        known |= {(item["id"], n) for n in names}

    used = set()

    def walk(value, key=""):
        if isinstance(value, dict):
            for k, v in value.items():
                walk(v, k)
            if value.get("value_type") == "variable" or value.get("input_type") == "variable":
                used.add(tuple(value["value"]))
        elif isinstance(value, list) and key.endswith("selector"):
            if value:
                used.add(tuple(value))
        elif isinstance(value, list):
            for v in value:
                walk(v)
        elif isinstance(value, str) and key != "code":
            used.update(tuple(m.split(".")) for m in re.findall(r"\{\{#([\w.]+)#\}\}", value))

    walk(document["graph"]["nodes"])
    assert used and used <= known, used - known


def test_queries_match_the_pipeline(request_):
    plan = good_plan()
    plan["queries"][0]["categories"] = ["cs.CL"]
    result = node("build_queries")(json.dumps(plan), request_.topic, **WINDOW)
    expected = build_query(Query(**plan["queries"][0]), request_.date_from, request_.date_to)
    assert result["queries"] == [expected]


def test_an_unusable_plan_falls_back_to_the_topic():
    result = node("build_queries")("sorry", "LLM pretraining", **WINDOW)
    assert '(ti:"pretraining" OR abs:"pretraining")' in result["queries"][0]
    assert json.loads(result["rules"])["include"]


def test_parsing_batches_and_failed_searches():
    papers = [make_paper(n) for n in range(1, 13)] + [make_paper(99, published="2026-09-05")]
    result = node("parse_papers")([feed(papers), feed(papers[:3]), ""], **WINDOW)
    assert [p["id"] for p in json.loads(result["papers"])] == [p.id for p in papers[:12]]
    assert [len(json.loads(b)) for b in result["batches"]] == [10, 2]
    assert "1 arXiv searches failed" in result["notes"]
    with pytest.raises(ValueError):
        node("parse_papers")(["", ""], **WINDOW)


def test_merging_ignores_invented_papers_and_retries_skipped_ones():
    good = {"decision": "include", "relevance": 4, "reason": "r"}
    reply = json.dumps({"decisions": [{"id": "2609.00001v1", **good}, {"id": "2609.99999", **good}]})
    papers = brief([make_paper(1), make_paper(2)])
    first = node("merge_screening")([reply, None], papers)
    assert list(json.loads(first["decisions"])) == ["2609.00001"]
    assert [p["id"] for p in json.loads(first["retry"][0])] == ["2609.00002"]
    second = json.dumps({"decisions": [{"id": "2609.00002", **good}]})
    assert node("merge_screening")([second], papers, first["decisions"])["retry"] == []


@pytest.mark.parametrize(
    ("summary", "synthesis"),
    [
        ("We train 3 models.", "[2609.00001] and [2609.00002]"),
        ("We train three models for 5 days.", "[2609.00001] gains 7%"),
        ("", "[2609.00001], [2609.00002] and [2609.99999]"),
    ],
)
def test_draft_checks_match_the_pipeline(summary, synthesis):
    papers = [make_paper(1), make_paper(2)]
    ids = [p.id for p in papers]
    reply = {"summaries": [{"id": i, "summary": summary} for i in ids], "synthesis": synthesis}
    targets = [*ids, SYNTHESIS]
    result = node("update_draft")(json.dumps(reply), "{}", brief(papers), ", ".join(targets))
    draft = Draft(summaries=dict.fromkeys(ids, summary), synthesis=synthesis)
    expected = [i.model_dump(exclude={"found_by"}) for i in check_draft(draft, papers, targets)]
    assert json.loads(result["problems"]) == expected


def test_judge():
    def judge(*values, minor="[]"):
        return node("judge")(*values, minor)

    checked = json.dumps({"a": "A “fast” result", "b": "B"})
    issue = {"target": "a", "quote": 'a "fast" result', "problem": "p", "fix": "f"}
    invented = {**issue, "quote": "never written"}
    assert judge('{"issues": []}', checked, "[]", "a, b")["verdict"] == "PASS"
    assert judge("fine by me", checked, "[]", "a, b")["verdict"] == "UNCHECKED"
    assert judge(json.dumps({"issues": [invented]}), checked, "[]", "a, b")["verdict"] == "PASS"
    result = judge(json.dumps({"issues": [issue]}), checked, "[]", "a, b")
    assert (result["verdict"], result["targets"]) == ("REVISE", "a")
    points = [{**issue, "verdict": "minor"}, {**issue, "verdict": "fine"}]
    earlier = json.dumps([{"target": "a", "problem": "outdated"}, {"target": "c", "problem": "still true"}])
    result = judge(json.dumps({"issues": points}), checked, "[]", "a, b", minor=earlier)
    assert result["verdict"] == "PASS"
    assert [i["problem"] for i in json.loads(result["minor"])] == ["still true", "p"]


@pytest.mark.parametrize(
    ("body", "code", "state", "message"),
    [
        ('{"id": "x", "status": "running"}', 200, "running", "still running"),
        ('{"id": "x", "status": "done", "markdown": "# R"}', 200, "done", "# R"),
        ('{"id": "x", "status": "failed", "error": "limit"}', 200, "failed", "limit"),
        ('{"detail": [{"msg": "bad date"}]}', 422, "failed", "bad date"),
        ("", 0, "failed", "stopped answering"),
    ],
)
def test_reading_a_job(body, code, state, message):
    result = node("read_job")(body, code)
    assert result["state"] == state and message in result["message"]
