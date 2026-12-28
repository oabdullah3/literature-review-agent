"""Runs both generated apps in graphon, the workflow engine Dify itself uses.

Only the outside is replaced: the model, arXiv, and the container that runs Code nodes. Dify's canvas import
is not covered here.
"""

import re
import threading
import time

import pytest
import uvicorn
from conftest import FakeModel, feed, good_reply, make_paper
from fastapi import FastAPI, Response

pytest.importorskip("graphon", reason="graphon needs Python 3.12 or 3.13")

from graphon import dsl  # noqa: E402
from graphon.dsl import code_runtime, node_factory  # noqa: E402
from graphon.dsl.slim.llm import SlimLLM  # noqa: E402
from graphon.model_runtime.entities.common_entities import I18nObject  # noqa: E402
from graphon.model_runtime.entities.model_entities import (  # noqa: E402
    AIModelEntity,
    FetchFrom,
    ModelPropertyKey,
    ModelType,
)
from test_dify_nodes import build  # noqa: E402

from litreview.api import create_app  # noqa: E402
from litreview.pipeline import run  # noqa: E402

INPUTS = {"date_from": "2026-08-31", "date_to": "2026-09-04", "notes": ""}


@pytest.fixture
def serve():
    """Start real local servers, because Dify's HTTP nodes make real requests."""
    running = []

    def start(app) -> str:
        server = uvicorn.Server(uvicorn.Config(app, port=0, log_level="error"))
        thread = threading.Thread(target=server.run, daemon=True)
        thread.start()
        running.append((server, thread))
        deadline = time.monotonic() + 10
        while not server.started:
            assert time.monotonic() < deadline, "the test server did not start"
            time.sleep(0.02)
        return f"http://127.0.0.1:{server.servers[0].sockets[0].getsockname()[1]}"

    yield start
    for server, thread in running:
        server.should_exit = True
        thread.join(5)


def execute(text: str, model: FakeModel, monkeypatch) -> str:
    """Run a Dify file and return its answer."""

    class ScriptedLLM(SlimLLM):
        def __init__(self, *, model_name, provider, **ignored):
            self._credentials = {}
            self._model_name, self._provider, self._parameters, self._stop = model_name, provider, {}, None

        def get_model_schema(self):
            return AIModelEntity(
                model=self._model_name,
                label=I18nObject(en_US=self._model_name),
                model_type=ModelType.LLM,
                fetch_from=FetchFrom.CUSTOMIZABLE_MODEL,
                model_properties={ModelPropertyKey.MODE: "chat", ModelPropertyKey.CONTEXT_SIZE: 100_000},
            )

        def _invoke_action(self, *, action, data):
            system, user = (m["content"] for m in data["prompt_messages"])
            reply = model.reply(system, user)
            return [{"delta": {"index": 0, "message": {"role": "assistant", "content": reply}}}]

    def sandbox(self, program):
        printed = []
        exec(program.code.replace("time.sleep(3)", "pass"), {"print": printed.append})
        return "\n".join(printed)

    monkeypatch.setattr(node_factory, "SlimLLM", ScriptedLLM)
    monkeypatch.setattr(code_runtime._DifySandboxClient, "run", sandbox)
    credentials = {
        "slim": {"plugin_folder": "unused"},
        "model_credentials": [{"vendor": "openai_api_compatible", "values": {"api_key": "unused"}}],
    }
    text = re.sub(r"retry_interval: \d+", "retry_interval: 10", text)
    engine = dsl.loads(text, credentials=credentials, start_inputs={"query": "LLM pretraining", **INPUTS})
    last = list(engine.run())[-1]
    assert hasattr(last, "outputs"), last
    return last.outputs["answer"]


def native_with(serve, papers) -> str:
    arxiv = FastAPI()
    arxiv.get("/query")(
        lambda search_query, max_results: Response(feed(papers), media_type="application/xml")
    )
    return build.to_yaml(build.native()).replace("https://export.arxiv.org/api", serve(arxiv))


def test_native_app_revises_only_what_failed(serve, model, monkeypatch):
    papers = [make_paper(n, "Bitcoin" if n == 12 else f"Paper {n}") for n in range(1, 13)]

    def forgetful(prompt, call):
        reply = good_reply("screen", prompt)
        if len(reply["decisions"]) > 5:
            reply["decisions"].pop(0)
        return reply

    def writer(prompt, call):
        reply = good_reply("write", prompt)
        if call == 1:
            reply["summaries"][0]["summary"] = "It gained 99%."
        return reply

    point = {"target": "2609.00002", "quote": "Summary", "problem": "wording", "verdict": "minor", "fix": "x"}
    model.overrides = {"screen": forgetful, "write": writer}
    model.overrides["dify-review"] = lambda prompt, call: {"issues": [point] if call == 1 else []}
    answer = execute(native_with(serve, papers), model, monkeypatch)
    assert "12 papers found, 12 screened: 11 included, 0 borderline, 1 excluded" in answer
    assert "Provisional" not in answer and "99%" not in answer
    assert "2609.00002: wording" in answer
    assert "Sections to write: 2609.00001\n" in model.prompts["write"][1]
    assert len(model.prompts["screen"]) == 3 and len(model.prompts["write"]) == 2
    assert "## Reading path for a beginner" in answer
    assert "{{" not in "".join(p for prompts in model.prompts.values() for p in prompts)


def test_native_app_stops_after_three_rounds(serve, model, monkeypatch):
    model.overrides["dify-review"] = lambda prompt, call: {
        "issues": [{"target": "2609.00001", "quote": "Summary of", "problem": "overstated", "fix": "soften"}]
    }
    answer = execute(native_with(serve, [make_paper(1), make_paper(2)]), model, monkeypatch)
    assert "**Provisional.**" in answer and "2609.00001: overstated" in answer
    assert len(model.prompts["write"]) == 3


def test_native_app_with_nothing_relevant(serve, model, monkeypatch):
    answer = execute(native_with(serve, [make_paper(1, "Bitcoin")]), model, monkeypatch)
    assert answer.startswith("No paper in this date range") and "write" not in model.prompts


def frontend_for(address: str) -> str:
    return build.to_yaml(build.frontend()).replace("http://host.docker.internal:8000", address)


def test_frontend_shows_the_review_from_the_service(serve, llm, arxiv, monkeypatch):
    service = create_app(runner=lambda r, progress: run(r, llm, arxiv, progress=progress), token="none")
    answer = execute(frontend_for(serve(service)), FakeModel(), monkeypatch)
    assert answer.startswith("# Literature review: LLM pretraining")


def test_frontend_explains_a_refused_request(serve, monkeypatch):
    service = create_app(runner=lambda r, progress: None, token="something else")
    answer = execute(frontend_for(serve(service)), FakeModel(), monkeypatch)
    assert answer == "The review service answered 401: missing or wrong API token"


def test_frontend_stops_when_the_service_is_not_running(monkeypatch):
    with pytest.raises(RuntimeError, match="(?i)connect"):
        execute(frontend_for("http://127.0.0.1:9"), FakeModel(), monkeypatch)
