"""The five model steps. Each has one job, and code decides whether to accept its answer."""

from __future__ import annotations

import json
import re
from collections.abc import Iterable
from concurrent.futures import ThreadPoolExecutor
from importlib.resources import files
from typing import Literal

from pydantic import BaseModel, Field, ValidationError, field_validator

from .arxiv import build_query
from .checks import cited_ids, normalise, sentences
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


def _planner(llm: LLM, request: Request, extra: str = "", attempts: int = 3) -> Plan:
    system, user = load_prompt("plan")

    def check(plan: Plan) -> str | None:
        for query in plan.queries:
            try:
                build_query(query, request.date_from, request.date_to)
            except ValueError as error:
                return str(error)
        return None

    prompt = fill(
        user,
        topic=request.topic,
        date_from=request.date_from.isoformat(),
        date_to=request.date_to.isoformat(),
        notes=request.notes or "none",
    )
    return llm.structured("plan", system, prompt + extra, Plan, check, attempts=attempts)


def make_plan(llm: LLM, request: Request) -> Plan:
    return _planner(llm, request)


def plan_problem(totals: list[int], most: int) -> str:
    """What is wrong with a plan's searches, judging only by how many papers each one matches."""
    if not any(totals):
        return (
            "None of the queries matches any paper. Use fewer concepts per query, "
            "or more synonyms and more common words. Stay on the topic."
        )
    if any(total > most for total in totals):
        return (
            f"Only the first {most} matches of a query can be read, and at least one query has more. "
            "Narrow each of those. A query must contain every main concept of the topic, each as its own "
            'list inside "all_of". A query with only one of the concepts finds papers from other fields. '
            "If a query already has them all, use more specific words. Leave the other queries as they are."
        )
    return ""


def revise_queries(llm: LLM, request: Request, plan: Plan, totals: list[int], problem: str) -> Plan:
    """Ask for better searches. The screening rules stay as they were."""
    found = [{**q.model_dump(), "matches": n} for q, n in zip(plan.queries, totals, strict=True)]
    extra = (
        f"\n\nYour earlier queries, with the number of papers each one matches:\n{_dump(found)}"
        f"\n\nProblem: {problem}\nReturn the full JSON object again with corrected queries."
    )
    return plan.model_copy(update={"queries": _planner(llm, request, extra).queries})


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


class _Verdicts(BaseModel):
    verdicts: list[dict]


class _Verdict(BaseModel):
    n: int
    source: str = Field(min_length=1)
    verdict: Literal["supported", "unsupported"]
    fix: str = ""

    @field_validator("verdict", mode="before")
    @classmethod
    def _plain(cls, value: object) -> object:
        return value.strip().lower() if isinstance(value, str) else value


class Checked(BaseModel):
    issues: list[Issue] = []
    judged: int = 0
    unjudged: list[str] = []


def _passages(papers: list[Paper], draft: Draft, targets: list[str]) -> list[tuple[str, str, list[Paper]]]:
    """Every passage to check, with only the papers it is about."""
    by_id = {p.id: p for p in papers}
    found = [(t, draft.text(t), [by_id[t]]) for t in targets if t != SYNTHESIS]
    if SYNTHESIS in targets:
        for paragraph in re.split(r"\n\s*\n", draft.synthesis):
            cited = cited_ids(paragraph)
            found.append((SYNTHESIS, paragraph, [p for p in papers if p.id in cited] or papers))
    return [passage for passage in found if passage[1].strip()]


def review(
    llm: LLM,
    topic: str,
    papers: list[Paper],
    draft: Draft,
    targets: list[str],
    approved: set[tuple[str, str]] | None = None,
    passes: int = 3,
) -> Checked:
    """Get a verdict on every sentence of `targets`. Sentences without one are asked about again.

    `approved` holds sentences that already passed. They are shown but not judged again, and new ones are
    added to it.
    """
    system, user = load_prompt("review")
    approved = set() if approved is None else approved
    passages = _passages(papers, draft, targets)
    # The comparison is checked one paragraph per call, and summaries a few per call.
    summaries = [p for p in passages if p[0] != SYNTHESIS]
    groups = [summaries[i : i + 4] for i in range(0, len(summaries), 4)]
    groups += [[p] for p in passages if p[0] == SYNTHESIS]

    def check(group: list[tuple[str, str, list[Paper]]]) -> Checked:
        numbered = [(target, text) for target, passage, _ in group for text in sentences(passage)]
        waiting = [n for n, item in enumerate(numbered, 1) if (item[0], normalise(item[1])) not in approved]
        shown: dict[str, list[dict]] = {}
        for n, (target, text) in enumerate(numbered, 1):
            shown.setdefault(target, []).append({"n": n, "text": text})
        verdicts: dict[int, _Verdict] = {}
        for _ in range(passes):
            missing = [n for n in waiting if n not in verdicts]
            if not missing:
                break
            prompt = fill(
                user,
                topic=topic,
                papers=_papers({p.id: p for _, _, about in group for p in about}.values()),
                passages=_dump([{"section": t, "sentences": s} for t, s in shown.items()]),
                numbers=", ".join(map(str, missing)),
            )
            try:
                reply = llm.structured("review", system, prompt, _Verdicts, temperature=0.0, attempts=1)
            except LLMOutputError:
                continue
            for item in reply.verdicts:
                try:
                    verdict = _Verdict.model_validate(item)
                except ValidationError:
                    continue
                if verdict.n in missing:
                    verdicts.setdefault(verdict.n, verdict)
        issues = [
            Issue(
                target=numbered[n - 1][0],
                quote=numbered[n - 1][1],
                problem=f"The abstract does not support this. It says: {v.source}",
                fix=v.fix,
                found_by="model",
            )
            for n, v in sorted(verdicts.items())
            if v.verdict == "unsupported"
        ]
        approved.update(
            (numbered[n - 1][0], normalise(numbered[n - 1][1]))
            for n, v in verdicts.items()
            if v.verdict == "supported"
        )
        unjudged = [numbered[n - 1][1] for n in waiting if n not in verdicts]
        return Checked(issues=issues, judged=len(verdicts), unjudged=unjudged)

    with ThreadPoolExecutor(max_workers=llm.settings.concurrency) as pool:
        parts = list(pool.map(check, groups))
    return Checked(
        issues=[i for part in parts for i in part.issues],
        judged=sum(part.judged for part in parts),
        unjudged=[text for part in parts for text in part.unjudged],
    )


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
