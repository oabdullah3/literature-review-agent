"""Stand-ins for the two outside services, so tests need no key and no network."""

from __future__ import annotations

import json
import os
import re
from collections.abc import Callable
from datetime import date
from pathlib import Path
from unittest import mock

import httpx
import pytest

from litreview.arxiv import Arxiv
from litreview.config import Settings
from litreview.llm import LLM
from litreview.models import Paper, Plan, Request
from litreview.steps import load_prompt

DIFY_REVIEW = Path(__file__).parents[1] / "dify/prompts/review.md"
STEP_BY_PROMPT = {load_prompt(name)[0]: name for name in ("plan", "screen", "write", "review", "path")}
STEP_BY_PROMPT[DIFY_REVIEW.read_text(encoding="utf-8").split("---user---", 1)[0].strip()] = "dify-review"


def block(prompt: str, heading: str):
    """Read the JSON that follows a heading in a filled prompt."""
    return json.JSONDecoder().raw_decode(prompt.split(f"{heading}\n", 1)[1])[0]


def verdicts(prompt: str, wrong: str | None = None) -> dict:
    """Approve every sentence that is asked about, except those containing `wrong`."""
    text = {s["n"]: s["text"] for p in block(prompt, "Passages:") for s in p["sentences"]}
    asked = [int(n) for n in re.search(r"Sentences to judge: (.*)", prompt).group(1).split(", ")]
    return {
        "verdicts": [
            {"n": n, "source": "less than that", "verdict": "unsupported", "fix": "soften"}
            if wrong and wrong in text[n]
            else {"n": n, "source": "the same", "verdict": "supported"}
            for n in asked
        ]
    }


def good_plan() -> dict:
    return {
        "queries": [{"all_of": [["pretraining"], ["LLM"]]}],
        "include": ["about pretraining"],
        "themes": ["Data"],
    }


def good_reply(step: str, prompt: str) -> dict:
    """What a well-behaved model would answer at each step."""
    if step == "plan":
        return good_plan()
    if step == "screen":
        return {
            "decisions": [
                {
                    "id": p["id"],
                    "decision": "exclude" if "Bitcoin" in p["title"] else "include",
                    "relevance": 4,
                    "reason": "main contribution",
                    "theme": "Data",
                }
                for p in block(prompt, "Papers:")
            ]
        }
    if step == "write":
        targets = re.search(r"Sections to write: (.*)", prompt).group(1).split(", ")
        ids = [p["id"] for p in block(prompt, "Papers:")]
        return {
            "summaries": [{"id": t, "summary": f"Summary of {t}."} for t in targets if t != "synthesis"],
            "synthesis": " ".join(f"[{i}]" for i in ids) if "synthesis" in targets else "",
        }
    if step == "review":
        return verdicts(prompt)
    if step == "dify-review":
        return {"issues": []}
    return {
        "prerequisites": [{"concept": "Language models", "why": "all papers use them"}],
        "steps": [
            {"id": p["id"], "why": "next", "goal": "explain it"}
            for p in block(prompt, "Papers and summaries:")
        ],
        "question": "What comes next?",
    }


class FakeModel:
    """Answers like a good model unless a step has a replacement in `overrides`."""

    def __init__(self):
        self.overrides: dict[str, Callable[[str, int], object]] = {}
        self.prompts: dict[str, list[str]] = {}

    def reply(self, system: str, user: str) -> str:
        step = STEP_BY_PROMPT[system]
        seen = self.prompts.setdefault(step, [])
        seen.append(user)
        answer = self.overrides[step](user, len(seen)) if step in self.overrides else good_reply(step, user)
        return answer if isinstance(answer, str) else json.dumps(answer)

    def __call__(self, request: httpx.Request) -> httpx.Response:
        messages = json.loads(request.content)["messages"]
        text = self.reply(messages[0]["content"], messages[1]["content"])
        return httpx.Response(
            200,
            json={
                "choices": [{"message": {"content": text}}],
                "usage": {"prompt_tokens": 10, "completion_tokens": 5},
            },
        )


def feed(papers: list[Paper], total: int | None = None) -> str:
    entries = "".join(
        f"<entry><id>http://arxiv.org/abs/{p.id}v1</id><title>{p.title}</title>"
        f"<published>{p.published}T10:00:00Z</published><summary>{p.abstract}</summary>"
        + "".join(f"<author><name>{a}</name></author>" for a in p.authors)
        + "</entry>"
        for p in papers
    )
    return (
        '<feed xmlns="http://www.w3.org/2005/Atom" xmlns:opensearch="http://a9.com/-/spec/opensearch/1.1/">'
        f"<opensearch:totalResults>{len(papers) if total is None else total}</opensearch:totalResults>"
        f"{entries}</feed>"
    )


def make_paper(
    number: int, title: str = "A paper", published: str = "2026-09-01", abstract: str = "We train 3 models."
):
    pid = f"2609.{number:05d}"
    return Paper(
        id=pid,
        title=title,
        published=published,
        authors=["Ada", "Ben"],
        abstract=abstract,
        link=f"https://arxiv.org/abs/{pid}v1",
    )


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch, tmp_path):
    """Keep your own settings and keys out of the tests: empty folder, no variables from this project."""
    monkeypatch.chdir(tmp_path)
    with mock.patch.dict(os.environ):
        for name in list(os.environ):
            if name.startswith(("LITREVIEW_", "OPENROUTER_", "DEEPSEEK_", "DIFY_")):
                del os.environ[name]
        yield


@pytest.fixture
def model() -> FakeModel:
    return FakeModel()


@pytest.fixture
def llm(model) -> LLM:
    settings = Settings("http://model.test/v1", "fake-model", concurrency=2)
    return LLM(settings, transport=httpx.MockTransport(model), sleep=lambda s: None)


@pytest.fixture
def papers() -> list[Paper]:
    return [make_paper(1, "Better data"), make_paper(2, "Faster training"), make_paper(3, "Bitcoin prices")]


@pytest.fixture
def arxiv(papers) -> Arxiv:
    return Arxiv(httpx.MockTransport(lambda r: httpx.Response(200, text=feed(papers))), sleep=lambda s: None)


@pytest.fixture
def request_() -> Request:
    return Request(topic="LLM pretraining", date_from=date(2026, 8, 31), date_to=date(2026, 9, 4))


@pytest.fixture
def plan() -> Plan:
    return Plan.model_validate(good_plan())
