import json

import httpx
import pytest

from litreview import cli
from litreview.dify_client import DifyError, run_workflow

ARGS = ["review", "LLM pretraining", "--from", "2026-08-31", "--to", "2026-09-04"]


def test_review_prints_the_review_and_saves_the_run(monkeypatch, capsys, tmp_path, llm, arxiv):
    monkeypatch.setattr(cli, "load_settings", lambda *a: None)
    monkeypatch.setattr(cli, "LLM", lambda settings: llm)
    monkeypatch.setattr(cli, "Arxiv", lambda: arxiv)
    assert cli.main([*ARGS, "--out", str(tmp_path)]) == 0
    printed = capsys.readouterr()
    assert printed.out.startswith("# Literature review") and "Screening 3 papers" in printed.err
    [folder] = tmp_path.iterdir()
    assert {f.name for f in folder.iterdir()} == {"review.md", "run.json", "plan.json", "record.json"}
    # A saved plan can be used again, which skips the planning call.
    planned = llm.usage["plan"]["calls"]
    assert cli.main([*ARGS, "--out", str(tmp_path), "--plan", str(folder / "plan.json")]) == 0
    assert llm.usage["plan"]["calls"] == planned
    assert cli.main(["compare", str(tmp_path / "*" / "record.json")]) == 0
    assert "| python | fake-model |" in capsys.readouterr().out


@pytest.mark.parametrize(
    "args",
    [
        ARGS,
        [*ARGS[:-1], "2026-01-01"],
        ["compare", "missing.json"],
        ["compare", "missing/*.json"],
        ["evaluate", "--dataset", "missing.json"],
    ],
)
def test_wrong_input_exits_with_2(capsys, args):
    assert cli.main(args) == 2
    assert capsys.readouterr().err.startswith("Error: ")


def sse(*events):
    lines = ["event: ping", ""] + [line for e in events for line in (f"data: {json.dumps(e)}", "")]
    return httpx.MockTransport(lambda r: httpx.Response(200, text="\n".join(lines)))


def node(title, **outputs):
    return {"event": "node_finished", "data": {"title": title, "outputs": outputs}}


def test_dify_run_becomes_a_comparable_record(request_):
    selection = {"candidates": ["a", "b"], "decisions": {"a": "include"}, "included": ["a"]}
    end = {"status": "succeeded", "total_tokens": 900, "elapsed_time": 12.34}
    stream = sse(
        {"event": "node_started", "data": {"title": "Plan"}},
        node("Select papers", record=json.dumps(selection)),
        node("Assemble", status="passed"),
        {"event": "message", "answer": "# Rev"},
        {"event": "message", "answer": "iew"},
        {"event": "workflow_finished", "data": end},
    )
    answer, record = run_workflow(request_, "http://dify.test/v1", "key", "m", transport=stream)
    assert answer == "# Review"
    assert (record.status, record.tokens, record.decisions) == ("passed", 900, {"a": "include"})


@pytest.mark.parametrize(
    "events",
    [
        [],
        [{"event": "error", "message": "quota"}],
        [{"event": "workflow_finished", "data": {"status": "failed", "error": "node failed"}}],
    ],
)
def test_dify_failures_are_errors(request_, events):
    with pytest.raises(DifyError):
        run_workflow(request_, "http://dify.test/v1", "key", "m", transport=sse(*events))
