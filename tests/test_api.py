import threading

import pytest
from fastapi.testclient import TestClient

from litreview.api import MAX_WAITING, create_app
from litreview.llm import LLMError
from litreview.pipeline import run

BODY = {"topic": "LLM pretraining", "date_from": "2026-08-31", "date_to": "2026-09-04"}


@pytest.fixture
def runner(llm, arxiv):
    return lambda request, progress: run(request, llm, arxiv, progress=progress)


def finish(client, **headers):
    job = client.post("/reviews", json=BODY, headers=headers).json()
    return client.get(f"/reviews/{job['id']}", params={"wait": 20}, headers=headers).json()


def test_start_and_read_a_review(runner):
    with TestClient(create_app(runner=runner, token="")) as client:
        job = finish(client)
    assert (job["status"], job["outcome"]) == ("done", "passed")
    assert job["markdown"].startswith("# Literature review: LLM pretraining")


@pytest.mark.parametrize(
    ("error", "shown"),
    [(LLMError("limit reached"), "limit reached"), (RuntimeError("private detail"), "server log")],
)
def test_failures_are_reported_without_internals(error, shown):
    def broken(request, progress):
        raise error

    with TestClient(create_app(runner=broken, token="")) as client:
        job = finish(client)
    assert job["status"] == "failed" and shown in job["error"] and "private" not in job["error"]


def test_token_is_required_when_set(runner):
    with TestClient(create_app(runner=runner, token="secret")) as client:
        assert client.post("/reviews", json=BODY).status_code == 401
        assert client.get("/health").status_code == 200
        assert finish(client, Authorization="Bearer secret")["status"] == "done"


def test_bad_input_and_unknown_jobs(runner):
    with TestClient(create_app(runner=runner, token="")) as client:
        assert client.post("/reviews", json={**BODY, "date_to": "2026-01-01"}).status_code == 422
        assert client.get("/reviews/nope").status_code == 404


def test_waiting_jobs_are_limited():
    release = threading.Event()

    def slow(request, progress):
        release.wait(20)
        raise LLMError("stopped")

    with TestClient(create_app(runner=slow, token="")) as client:
        codes = [client.post("/reviews", json=BODY).status_code for _ in range(MAX_WAITING + 1)]
        release.set()
    assert codes == [202] * MAX_WAITING + [429]
