"""The whole run: plan, search, screen, write, check, reading path."""

from __future__ import annotations

import time
from collections.abc import Callable

from . import steps
from .arxiv import Arxiv, ArxivError, build_query
from .checks import check_draft
from .config import Limits
from .llm import LLM, LLMOutputError
from .models import SYNTHESIS, Draft, Issue, Plan, PlanCheck, Request, Result, Round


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
    search_problems: list[str] = []

    if plan is None:
        progress("Planning the search")
        plan = steps.make_plan(llm, request)
        plan, plan_checks = _improve_searches(llm, arxiv, request, plan, limits.per_query, progress)
    else:
        plan_checks = []

    progress(f"Searching arXiv ({len(plan.queries)} queries)")
    queries = [build_query(q, request.date_from, request.date_to) for q in plan.queries]
    papers, searches, cut = arxiv.collect(
        queries, request.date_from, request.date_to, limits.per_query, limits.candidates
    )
    failed = sum(bool(s.error) for s in searches)
    if failed:
        warnings.append(f"{failed} of {len(searches)} arXiv searches failed, so papers may be missing.")
    if any(s.total > s.returned for s in searches if not s.error):
        search_problems.append(
            f"At least one search matched more papers than the {limits.per_query} that were read."
        )
    if cut:
        search_problems.append(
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
        plan_checks=plan_checks,
        searches=searches,
        papers=papers,
        decisions={p.id: decisions[p.id] for p in papers if p.id in decisions},
        unscreened=unscreened,
        included=[p.id for p in reviewed],
        not_summarised=[p.id for p in left_out],
        draft=draft,
        rounds=rounds,
        path=path,
        search_problems=search_problems,
        warnings=warnings,
        usage=llm.usage,
        seconds=round(time.monotonic() - started, 1),
    )


def _improve_searches(
    llm: LLM, arxiv: Arxiv, request: Request, plan: Plan, per_query: int, progress, tries: int = 2
) -> tuple[Plan, list[PlanCheck]]:
    """Count what each search matches, and have the plan corrected if that shows a problem."""
    checks: list[PlanCheck] = []
    plans: list[Plan] = []
    for attempt in range(tries + 1):
        progress("Counting matches on arXiv")
        try:
            totals = [
                arxiv.count(build_query(q, request.date_from, request.date_to), per_query)
                for q in plan.queries
            ]
        except ArxivError:
            break  # the search itself retries and reports this
        plans.append(plan)
        checks.append(PlanCheck(queries=plan.queries, totals=totals))
        problem = steps.plan_problem(totals, per_query)
        if not problem or attempt == tries:
            break
        progress(f"Rewriting the searches, which match {', '.join(map(str, totals))} papers")
        try:
            plan = steps.revise_queries(llm, request, plan, totals, problem)
        except LLMOutputError:
            break
    if not plans:
        return plan, checks
    # A rewrite can make things worse. Prefer finding something, then having the least left unread.
    unread = [(not any(c.totals), sum(max(0, n - per_query) for n in c.totals)) for c in checks]
    best = min(range(len(plans)), key=lambda i: (unread[i], -i))
    return plans[best], checks


def _write_and_check(llm, topic, papers, max_rounds, warnings, progress) -> tuple[Draft, list[Round], str]:
    draft = Draft()
    rounds: list[Round] = []
    issues: list[Issue] = []
    approved: set[tuple[str, str]] = set()
    unjudged: dict[str, int] = {}
    targets = [p.id for p in papers] + [SYNTHESIS]
    for number in range(1, max_rounds + 1):
        progress(f"Round {number}: {'writing' if number == 1 else 'revising'} {len(targets)} sections")
        draft = steps.write(llm, topic, papers, draft, targets, issues)
        progress(f"Round {number}: checking")
        issues = check_draft(draft, papers, targets)
        checked = steps.review(llm, topic, papers, draft, targets, approved)
        issues += checked.issues
        rounds.append(
            Round(
                number=number,
                targets=targets,
                issues=issues,
                judged=checked.judged,
                unjudged=checked.unjudged,
            )
        )
        if checked.unjudged and not checked.judged:
            warnings.append("The reviewer gave no usable answer, so the last draft was only checked by code.")
            return draft, rounds, "provisional"
        unjudged = {**unjudged, **{t: 0 for t in targets}, **_count_by_section(draft, checked.unjudged)}
        if not issues:
            left = sum(unjudged.values())
            if left:
                warnings.append(f"The reviewer gave no usable verdict on {left} sentences.")
            return draft, rounds, "provisional" if left else "passed"
        # Only sections with problems go back, so an approved section can't get worse.
        flagged = {i.target for i in issues}
        targets = [t for t in targets if t in flagged]
    return draft, rounds, "provisional"


def _count_by_section(draft: Draft, texts: list[str]) -> dict[str, int]:
    sections = {**draft.summaries, SYNTHESIS: draft.synthesis}
    counts = {name: sum(text in body for text in texts) for name, body in sections.items()}
    return {name: count for name, count in counts.items() if count}
