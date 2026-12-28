"""The five model steps. Each has one job, and code decides whether to accept its answer."""

from __future__ import annotations

import json
import re
from collections.abc import Iterable
from concurrent.futures import ThreadPoolExecutor
from importlib.resources import files

from pydantic import BaseModel, ValidationError

from .arxiv import build_query
from .checks import normalise
from .llm import LLM, LLMOutputError
from .models import SYNTHESIS, Decision, Draft, Issue, LearningPath, Paper, Plan, Request


def load_prompt(name: str) -> tuple[str, str]:
    text = (files("litreview") / "prompts" / f"{name}.md").read_text(encoding="utf-8")
    system, user = text.split("---user---", 1)
    return system.strip(), user.strip()


def fill(template: str, **values: str) -> str:
    """Fill {{name}} slots in one pass, so text inside a value is never treated as a slot."""
    return re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], template)


def _dump(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, indent=1)


def _papers(papers: Iterable[Paper]) -> str:
    return _dump([{"id": p.id, "title": p.title, "abstract": p.abstract} for p in papers])


def rules_text(plan: Plan) -> str:
    return _dump(plan.model_dump(include={"include", "borderline", "exclude", "themes"}))


def make_plan(llm: LLM, request: Request) -> Plan:
    system, user = load_prompt("plan")

    def check(plan: Plan) -> str | None:
        for query in plan.queries:
            try:
                build_query(query, request.date_from, request.date_to)
            except ValueError as error:
                return str(error)
        return None

    return llm.structured(
        "plan",
        system,
        fill(
            user,
            topic=request.topic,
            date_from=request.date_from.isoformat(),
            date_to=request.date_to.isoformat(),
            notes=request.notes or "none",
        ),
        Plan,
        check,
    )


class _Decisions(BaseModel):
    decisions: list[dict]


def screen(
    llm: LLM,
    topic: str,
    plan: Plan,
    papers: list[Paper],
    batch_size: int = 10,
    passes: int = 3,
) -> tuple[dict[str, Decision], list[str]]:
    """Judge papers in small batches. Any paper without a valid decision is asked about again."""
    system, user = load_prompt("screen")
    decisions: dict[str, Decision] = {}

    def judge(batch: list[Paper]) -> list[Decision]:
        prompt = fill(user, topic=topic, rules=rules_text(plan), papers=_papers(batch))
        try:
            reply = llm.structured("screen", system, prompt, _Decisions, temperature=0.0, attempts=1)
        except LLMOutputError:
            return []  # these papers are picked up by the next pass
        asked = {p.id for p in batch}
        valid = []
        for item in reply.decisions:
            try:
                decision = Decision.model_validate(item)
            except ValidationError:
                continue
            if decision.id in asked:
                valid.append(decision)
        return valid

    with ThreadPoolExecutor(max_workers=llm.settings.concurrency) as pool:
        for _ in range(passes):
            missing = [p for p in papers if p.id not in decisions]
            if not missing:
                break
            batches = [missing[i : i + batch_size] for i in range(0, len(missing), batch_size)]
            for found in pool.map(judge, batches):
                for decision in found:
                    decisions.setdefault(decision.id, decision)
    return decisions, [p.id for p in papers if p.id not in decisions]


class _Summary(BaseModel):
    id: str
    summary: str


class _Written(BaseModel):
    summaries: list[_Summary] = []
    synthesis: str = ""


def write(
    llm: LLM, topic: str, papers: list[Paper], draft: Draft, targets: list[str], issues: list[Issue]
) -> Draft:
    """Write or revise only `targets`. Text that already passed review cannot be changed by a revision."""
    system, user = load_prompt("write")
    written = llm.structured(
        "write",
        system,
        fill(
            user,
            topic=topic,
            targets=", ".join(targets),
            papers=_papers(_relevant(papers, targets)),
            current=_dump({t: draft.text(t) for t in targets}) if issues else "none, this is the first draft",
            issues=_dump([i.model_dump(include={"target", "quote", "problem", "fix"}) for i in issues])
            if issues
            else "none",
        ),
        _Written,
        lambda w: None if w.summaries or w.synthesis else "it contains no summaries and no synthesis",
        temperature=0.3,
    )
    summaries = dict(draft.summaries)
    for item in written.summaries:
        if item.id in targets and item.summary.strip():
            summaries[item.id] = item.summary.strip()
    synthesis = draft.synthesis
    if SYNTHESIS in targets and written.synthesis.strip():
        synthesis = written.synthesis.strip()
    return Draft(summaries=summaries, synthesis=synthesis)


class _Issues(BaseModel):
    class Item(BaseModel):
        target: str
        quote: str
        problem: str
        verdict: str = "wrong"  # an unknown or missing verdict counts as a real problem
        fix: str = ""

    issues: list[Item]


def review(
    llm: LLM, topic: str, papers: list[Paper], draft: Draft, targets: list[str]
) -> tuple[list[Issue], list[Issue], int]:
    """Ask for unsupported claims. Returns real problems, minor points, and how many complaints were dropped.

    A complaint is dropped if its quote isn't in the draft, or if the reviewer decided the text is fine.
    """
    system, user = load_prompt("review")
    reply = llm.structured(
        "review",
        system,
        fill(
            user,
            topic=topic,
            targets=", ".join(targets),
            papers=_papers(_relevant(papers, targets)),
            draft=_dump({t: draft.text(t) for t in targets}),
        ),
        _Issues,
        temperature=0.0,
    )
    wrong, minor = [], []
    for item in reply.issues:
        quote, verdict = normalise(item.quote), normalise(item.verdict)
        in_draft = item.target in targets and quote and quote in normalise(draft.text(item.target))
        if in_draft and verdict != "fine":
            issue = Issue(**item.model_dump(exclude={"verdict"}), found_by="model")
            (minor if verdict == "minor" else wrong).append(issue)
    return wrong, minor, len(reply.issues) - len(wrong) - len(minor)


def plan_reading(llm: LLM, topic: str, papers: list[Paper], draft: Draft) -> LearningPath:
    system, user = load_prompt("path")
    wanted = sorted(p.id for p in papers)

    def check(path: LearningPath) -> str | None:
        got = sorted(step.id for step in path.steps)
        return None if got == wanted else f"steps must contain each of these IDs exactly once: {wanted}"

    content = [{"id": p.id, "title": p.title, "summary": draft.text(p.id)} for p in papers]
    return llm.structured(
        "path", system, fill(user, topic=topic, papers=_dump(content)), LearningPath, check, temperature=0.3
    )


def _relevant(papers: list[Paper], targets: list[str]) -> list[Paper]:
    return papers if SYNTHESIS in targets else [p for p in papers if p.id in targets]
