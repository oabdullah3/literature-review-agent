"""HTTP API. A review takes minutes, so clients start a job and then ask for its result."""

from __future__ import annotations

import logging
import os
import secrets
import threading
from collections import OrderedDict
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from contextlib import asynccontextmanager
from typing import Annotated, Literal
from uuid import uuid4

from fastapi import Depends, FastAPI, Header, HTTPException, Query
from pydantic import BaseModel

from . import __version__
from .arxiv import Arxiv, ArxivError
from .config import Limits, Settings
from .llm import LLM, LLMError, LLMOutputError
from .models import Request, Result
from .pipeline import run
from .render import render

log = logging.getLogger("litreview")
MAX_WAITING = 5  # jobs queued or running at once
MAX_KEPT = 100  # finished jobs kept in memory


class Job(BaseModel):
    id: str
    status: Literal["queued", "running", "done", "failed"] = "queued"
    step: str = ""
    outcome: str = ""  # passed, provisional or empty
    markdown: str = ""
    error: str = ""


Runner = Callable[[Request, Callable[[str], None]], Result]


class Jobs:
    """Runs one review at a time, because arXiv allows one request every three seconds."""

    def __init__(self, runner: Runner):
        self._runner = runner
        self._jobs: OrderedDict[str, tuple[Job, threading.Event]] = OrderedDict()
        self._lock = threading.Lock()
        self._pool = ThreadPoolExecutor(max_workers=1)

    def start(self, request: Request) -> Job | None:
        with self._lock:
            if sum(not done.is_set() for _, done in self._jobs.values()) >= MAX_WAITING:
                return None
            while len(self._jobs) >= MAX_KEPT:
                oldest = next(k for k, (_, done) in self._jobs.items() if done.is_set())
                del self._jobs[oldest]
            job, done = Job(id=uuid4().hex), threading.Event()
            self._jobs[job.id] = (job, done)
        self._pool.submit(self._work, job, done, request)
        return job

    def get(self, job_id: str, wait: float) -> Job | None:
        found = self._jobs.get(job_id)
        if not found:
            return None
        job, done = found
        done.wait(wait)
        return job

    def close(self) -> None:
        self._pool.shutdown(wait=False, cancel_futures=True)

    def _work(self, job: Job, done: threading.Event, request: Request) -> None:
        def progress(message: str) -> None:
            job.step = message

        job.status = "running"
        try:
            result = self._runner(request, progress)
            job.markdown, job.outcome = render(result), result.status
            job.status = "done"
        except (ArxivError, LLMError, LLMOutputError) as error:
            job.error, job.status = str(error), "failed"
        except Exception:
            log.exception("review %s failed", job.id)
            job.error, job.status = "unexpected error, see the server log", "failed"
        finally:
            done.set()


def create_app(
    settings: Settings | None = None,
    limits: Limits | None = None,
    runner: Runner | None = None,
    token: str | None = None,
) -> FastAPI:
    if runner is None:
        if settings is None:
            raise ValueError("create_app needs settings or a runner")

        def runner(request: Request, progress: Callable[[str], None]) -> Result:
            return run(request, LLM(settings), Arxiv(), limits=limits, progress=progress)

    token = os.environ.get("LITREVIEW_API_TOKEN", "") if token is None else token
    jobs = Jobs(runner)

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        yield
        jobs.close()

    def authorise(authorization: Annotated[str, Header()] = "") -> None:
        if token and not secrets.compare_digest(authorization.encode(), f"Bearer {token}".encode()):
            raise HTTPException(401, "missing or wrong API token")

    app = FastAPI(title="Literature Review Agent", version=__version__, lifespan=lifespan)

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.post("/reviews", status_code=202, dependencies=[Depends(authorise)])
    def start_review(request: Request) -> Job:
        job = jobs.start(request)
        if job is None:
            raise HTTPException(429, "too many reviews are waiting, try again later")
        return job

    @app.get("/reviews/{job_id}", dependencies=[Depends(authorise)])
    def read_review(job_id: str, wait: Annotated[float, Query(ge=0, le=50)] = 0) -> Job:
        """`wait` holds the request open for up to that many seconds, until the review finishes."""
        job = jobs.get(job_id, wait)
        if job is None:
            raise HTTPException(404, "no such review")
        return job

    return app
