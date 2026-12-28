"""Turn a result into Markdown. Titles, dates, links and counts come from arXiv, never from a model."""

from __future__ import annotations

import re
from collections import Counter

from .checks import ARXIV_ID
from .models import Result


def render(result: Result) -> str:
    request = result.request
    papers = {p.id: p for p in result.papers}
    lines = [
        f"# Literature review: {request.topic}",
        "",
        f"arXiv papers first submitted {request.date_from} to {request.date_to}.",
        "",
    ]
    if result.status == "provisional":
        lines += [
            "> **Provisional.** Some problems were still open when the review stopped. "
            "They are listed under Open problems.",
            "",
        ]

    if result.search_problems:
        lines += [
            "> **Incomplete search.** "
            + " ".join(result.search_problems)
            + " Relevant papers may be missing. "
            "Try a narrower topic or fewer days.",
            "",
        ]

    if result.included:
        lines += ["## Papers", ""]
        for pid in result.included:
            paper, decision = papers[pid], result.decisions[pid]
            authors = ", ".join(paper.authors[:3]) + (" et al." if len(paper.authors) > 3 else "")
            lines += [
                f"### {paper.title}",
                "",
                f"[{pid}]({paper.link}) · {paper.published} · {authors}",
                "",
                f"**Theme:** {decision.theme or 'none given'}  ",
                f"**Why it is included:** {decision.reason}",
                "",
                result.draft.text(pid) or "*No summary was produced for this paper.*",
                "",
            ]
        lines += [
            "## How the papers fit together",
            "",
            _link(result.draft.synthesis, papers) or "*No comparison was produced.*",
            "",
        ]
    else:
        lines += ["No paper in this date range met the rules for inclusion.", ""]

    if result.path:
        lines += ["## Reading path for a beginner", "", "**Know first**", ""]
        lines += [f"- **{p.concept}:** {p.why}" for p in result.path.prerequisites]
        lines += ["", "**Read in this order**", ""]
        for number, step in enumerate(result.path.steps, 1):
            paper = papers[step.id]
            lines += [f"{number}. [{paper.title}]({paper.link})", f"   - Why now: {step.why}"]
            lines += [f"   - Goal: {step.goal}"]
        lines += ["", f"**Open question:** {result.path.question}", ""]

    lines += _also_relevant(result, papers)
    lines += _coverage(result, papers)
    return "\n".join(lines).rstrip() + "\n"


def _also_relevant(result: Result, papers: dict) -> list[str]:
    """Included papers over the size limit, by theme, with the reason the screening gave for each."""
    if not result.not_summarised:
        return []
    themes: dict[str, list[str]] = {}
    for pid in result.not_summarised:
        themes.setdefault(result.decisions[pid].theme.strip() or "Other", []).append(pid)
    lines = [
        "## Also relevant",
        "",
        f"These {len(result.not_summarised)} papers were included too, but are over the limit for summaries. "
        "The notes come from the screening step and were not checked.",
        "",
    ]
    for theme, ids in themes.items():
        lines += [f"**{theme}**", ""]
        lines += [f"- [{papers[i].title}]({papers[i].link}): {result.decisions[i].reason}" for i in ids]
        lines.append("")
    return lines


def _coverage(result: Result, papers: dict) -> list[str]:
    counts = Counter(d.decision for d in result.decisions.values())
    lines = [
        "## Coverage and limits",
        "",
        f"- {len(papers)} papers found, {len(result.decisions)} screened: {counts['include']} included, "
        f"{counts['borderline']} borderline, {counts['exclude']} excluded.",
    ]
    if result.unscreened:
        lines.append(
            f"- Not screened, because the model gave no valid answer: {_ids(result.unscreened, papers)}."
        )
    if result.not_summarised:
        lines.append(
            f"- Included but not summarised: {len(result.not_summarised)}, listed under Also relevant."
        )
    borderline = [k for k, d in result.decisions.items() if d.decision == "borderline"]
    if borderline:
        lines.append(f"- Borderline, worth a look: {_ids(borderline, papers)}.")
    lines += [f"- {warning}" for warning in result.warnings]
    lines += [
        "- Based on titles and abstracts only. No full paper was read.",
        "- arXiv keyword search misses papers that use other words for the topic.",
        "",
    ]
    if result.status == "provisional" and result.rounds and result.rounds[-1].issues:
        lines += ["## Open problems", ""]
        lines += [f"- {i.target}: {i.problem}" for i in result.rounds[-1].issues]
        lines.append("")
    return lines


def _ids(ids: list[str], papers: dict) -> str:
    return ", ".join(f"[{i}]({papers[i].link})" for i in ids)


def _link(text: str, papers: dict) -> str:
    """Make cited IDs clickable, whether written [id], [id, id] or bare."""

    def one(match: re.Match) -> str:
        pid = re.sub(r"v\d+$", "", match.group(0))
        return f"[{pid}]({papers[pid].link})" if pid in papers else match.group(0)

    bare = re.sub(rf"\[((?:{ARXIV_ID.pattern}[,;\s]*)+)\]", r"(\1)", text)
    return ARXIV_ID.sub(one, bare)
