"""The whole run: plan, search, screen, write, check, reading path."""

from __future__ import annotations

import time
from collections.abc import Callable

from . import steps
from .arxiv import Arxiv, build_query
from .checks import check_draft
from .config import Limits
from .llm import LLM, LLMOutputError
from .models import SYNTHESIS, Draft, Issue, Plan, Request, Result, Round


def run(
    request: Request,
    llm: LLM,
    arxiv: Arxiv,
    plan: Plan | None = None,
    limits: Limits | None = None,
    progress: Callable[[str], None] = lambda message: None,
) -> Result:
    limits = limits or Limits()
    started = time.monotonic()
    warnings: list[str] = []

    if plan is None:
        progress("Planning the search")
        plan = steps.make_plan(llm, request)

    progress(f"Searching arXiv ({len(plan.queries)} queries)")
    queries = [build_query(q, request.date_from, request.date_to) for q in plan.queries]
    papers, searches, cut = arxiv.collect(
        queries, request.date_from, request.date_to, limits.per_query, limits.candidates
    )
    failed = sum(bool(s.error) for s in searches)
    if failed:
        warnings.append(f"{failed} of {len(searches)} arXiv searches failed, so papers may be missing.")
    if any(s.total > s.returned for s in searches if not s.error):
        warnings.append(f"At least one search had more matches than the {limits.per_query} that were read.")
    if cut:
        warnings.append(
            f"{cut} more papers were found but not screened, over the limit of {limits.candidates}."
        )

    progress(f"Screening {len(papers)} papers")
    decisions, unscreened = steps.screen(llm, request.topic, plan, papers, limits.batch_size)

    # Strongest matches first; the sort is stable, so equal scores keep arXiv's relevance order.
    chosen = sorted(
        (p for p in papers if p.id in decisions and decisions[p.id].decision == "include"),
        key=lambda p: -decisions[p.id].relevance,
    )
    reviewed, left_out = chosen[: limits.summarised], chosen[limits.summarised :]

    draft, rounds, path, status = Draft(), [], None, "empty"
    if reviewed:
        draft, rounds, status = _write_and_check(
            llm, request.topic, reviewed, limits.rounds, warnings, progress
        )
        progress("Planning the reading path")
        try:
            path = steps.plan_reading(llm, request.topic, reviewed, draft)
        except LLMOutputError:
            warnings.append("The model did not produce a valid reading path, so it was left out.")

    return Result(
        request=request,
        model=llm.settings.model,
        status=status,
        plan=plan,
        searches=searches,
        papers=papers,
        decisions={p.id: decisions[p.id] for p in papers if p.id in decisions},
        unscreened=unscreened,
        included=[p.id for p in reviewed],
        not_summarised=[p.id for p in left_out],
        draft=draft,
        rounds=rounds,
        path=path,
        warnings=warnings,
        usage=llm.usage,
        seconds=round(time.monotonic() - started, 1),
    )


def _write_and_check(llm, topic, papers, max_rounds, warnings, progress) -> tuple[Draft, list[Round], str]:
    draft = Draft()
    rounds: list[Round] = []
    issues: list[Issue] = []
    targets = [p.id for p in papers] + [SYNTHESIS]
    for number in range(1, max_rounds + 1):
        progress(f"Round {number}: {'writing' if number == 1 else 'revising'} {len(targets)} sections")
        draft = steps.write(llm, topic, papers, draft, targets, issues)
        progress(f"Round {number}: checking")
        issues = check_draft(draft, papers, targets)
        try:
            wrong, minor, discarded = steps.review(llm, topic, papers, draft, targets)
        except LLMOutputError:
            warnings.append("The reviewer gave no usable answer, so the last draft was only checked by code.")
            rounds.append(Round(number=number, targets=targets, issues=issues))
            return draft, rounds, "provisional"
        issues += wrong
        rounds.append(Round(number=number, targets=targets, issues=issues, minor=minor, discarded=discarded))
        if not issues:
            return draft, rounds, "passed"
        # Only sections with problems go back, so an approved section can't get worse.
        flagged = {i.target for i in issues}
        targets = [t for t in targets if t in flagged]
    return draft, rounds, "provisional"
