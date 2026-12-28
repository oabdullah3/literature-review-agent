"""The data that moves between pipeline steps."""

from __future__ import annotations

import re
from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator

SYNTHESIS = "synthesis"  # the draft section that compares papers; every other section is a paper ID


class Request(BaseModel):
    """What the user asked for."""

    topic: str = Field(min_length=3, max_length=500)
    date_from: date
    date_to: date
    notes: str = Field(default="", max_length=4000, description="Extra rules for what counts as relevant")

    @field_validator("topic")
    @classmethod
    def _one_line(cls, value: str) -> str:
        return " ".join(value.split())

    @model_validator(mode="after")
    def _ordered(self) -> Request:
        if self.date_from > self.date_to:
            raise ValueError("the start date is after the end date")
        return self


class Paper(BaseModel):
    id: str  # without the version suffix
    title: str
    published: str  # first submission, YYYY-MM-DD
    authors: list[str]
    abstract: str
    link: str


class Query(BaseModel):
    """A search as plain terms. Code turns it into arXiv syntax, so the model never writes that syntax."""

    all_of: list[list[str]] = Field(min_length=1, max_length=4)
    categories: list[str] = []


class Plan(BaseModel):
    queries: list[Query] = Field(min_length=1, max_length=4)
    include: list[str] = Field(min_length=1)
    borderline: list[str] = []
    exclude: list[str] = []
    themes: list[str] = Field(min_length=1)


class Decision(BaseModel):
    id: str
    decision: Literal["include", "borderline", "exclude"]
    relevance: int = Field(ge=1, le=5)
    reason: str = Field(min_length=1)
    theme: str = ""

    @field_validator("id")
    @classmethod
    def _no_version(cls, value: str) -> str:
        return re.sub(r"v\d+$", "", value.strip())


class Draft(BaseModel):
    summaries: dict[str, str] = {}
    synthesis: str = ""

    def text(self, target: str) -> str:
        return self.synthesis if target == SYNTHESIS else self.summaries.get(target, "")


class Issue(BaseModel):
    target: str  # a paper ID or "synthesis"
    problem: str
    fix: str
    found_by: Literal["code", "model"]
    quote: str = ""


class Round(BaseModel):
    number: int
    targets: list[str]
    issues: list[Issue]
    judged: int = 0  # sentences the reviewer gave a verdict on
    unjudged: list[str] = []  # sentences it never gave a usable verdict on


class Prerequisite(BaseModel):
    concept: str
    why: str


class PathStep(BaseModel):
    id: str
    why: str
    goal: str


class LearningPath(BaseModel):
    prerequisites: list[Prerequisite] = Field(min_length=1)
    steps: list[PathStep] = Field(min_length=1)
    question: str


class SearchLog(BaseModel):
    query: str
    total: int = 0
    returned: int = 0
    error: str = ""


class PlanCheck(BaseModel):
    """How many papers each search of one plan matches."""

    queries: list[Query]
    totals: list[int]


class RunRecord(BaseModel):
    """The part of a run that can be compared between systems."""

    system: str
    model: str
    topic: str
    candidates: list[str]
    decisions: dict[str, str]
    status: str
    tokens: int
    seconds: float


class Result(BaseModel):
    request: Request
    model: str
    status: Literal["passed", "provisional", "empty"]
    plan: Plan
    plan_checks: list[PlanCheck] = []  # one per version of the plan, the last being the newest
    searches: list[SearchLog]
    papers: list[Paper]
    decisions: dict[str, Decision]
    unscreened: list[str]
    included: list[str]
    not_summarised: list[str]
    draft: Draft
    rounds: list[Round]
    path: LearningPath | None
    search_problems: list[str] = []  # shown at the top of the review
    warnings: list[str]
    usage: dict[str, dict[str, int]]
    seconds: float

    def record(self) -> RunRecord:
        return RunRecord(
            system="python",
            model=self.model,
            topic=self.request.topic,
            candidates=[p.id for p in self.papers],
            decisions={k: d.decision for k, d in self.decisions.items()},
            status=self.status,
            tokens=sum(u["input_tokens"] + u["output_tokens"] for u in self.usage.values()),
            seconds=self.seconds,
        )
