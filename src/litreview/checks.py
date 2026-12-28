"""Checks on the draft that need no model: missing text, made-up numbers and wrong citations."""

from __future__ import annotations

import re

from .models import SYNTHESIS, Draft, Issue, Paper

ARXIV_ID = re.compile(r"\b\d{4}\.\d{4,5}(?:v\d+)?\b")
NUMBER = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?")
ABBREVIATION = re.compile(r"\b(?:et al|e\.g|i\.e|vs|cf|approx|Fig|Eq|Dr|St|No|[A-Z])\.$")
WORDS = {
    word: float(value)
    for value, word in enumerate(
        "zero one two three four five six seven eight nine ten eleven twelve".split()
    )
}


def normalise(text: str) -> str:
    """Lower case with plain quotes and single spaces, for comparing a quote with its source."""
    text = text.translate(str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-"}))
    return " ".join(text.lower().split())


def sentences(text: str) -> list[str]:
    """Split into sentences. A full stop inside a number or after a common abbreviation doesn't count."""
    parts = re.split(r"(?<=[.!?])\s+(?=[\"'“‘(\[]*[A-Z0-9])|(?<=[.!?][\"'”’)\]])\s+(?=[A-Z])", text.strip())
    whole: list[str] = []
    for part in parts:
        if whole and ABBREVIATION.search(whole[-1]):
            whole[-1] += f" {part}"
        elif part.strip():
            whole.append(part.strip())
    return whole


def cited_ids(text: str) -> set[str]:
    return {re.sub(r"v\d+$", "", i) for i in ARXIV_ID.findall(text)}


def numbers(text: str) -> dict[float, str]:
    """Every number written in digits, keyed by value. arXiv IDs don't count."""
    text = ARXIV_ID.sub(" ", text).replace("{,}", ",")  # {,} is how LaTeX writes 10{,}000
    return {float(found.replace(",", "")): found for found in NUMBER.findall(text)}


def _known_numbers(papers: list[Paper]) -> set[float]:
    text = " ".join(f"{p.title} {p.abstract}" for p in papers)
    return set(numbers(text)) | {WORDS[w] for w in re.findall(r"[a-z]+", text.lower()) if w in WORDS}


def check_draft(draft: Draft, papers: list[Paper], targets: list[str]) -> list[Issue]:
    issues = []

    def add(target: str, problem: str, fix: str, quote: str = "") -> None:
        issues.append(Issue(target=target, problem=problem, fix=fix, quote=quote, found_by="code"))

    by_id = {p.id: p for p in papers}
    for target in targets:
        text = draft.text(target)
        if not text:
            add(target, "this section is missing", "write it")
            continue
        sources = papers if target == SYNTHESIS else [by_id[target]]
        known = _known_numbers(sources)
        for value, found in numbers(text).items():
            if value not in known:
                where = "any of the abstracts" if target == SYNTHESIS else "the abstract"
                add(
                    target,
                    f"the number {found} is not in {where}",
                    "remove it or copy the correct one",
                    found,
                )
        cited = cited_ids(text)
        if target == SYNTHESIS:
            for unknown in sorted(cited - set(by_id)):
                add(target, f"{unknown} is not one of the reviewed papers", "remove the citation", unknown)
            for uncited in sorted(set(by_id) - cited):
                add(target, f"{uncited} is never cited", f"mention it as [{uncited}] where it fits")
    return issues
