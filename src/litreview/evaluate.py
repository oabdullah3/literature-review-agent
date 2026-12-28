"""Measures for screening quality and for comparing runs of different systems."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable
from itertools import combinations
from pathlib import Path
from statistics import mean

from pydantic import BaseModel

from . import steps
from .checks import sentences
from .llm import LLM
from .models import Draft, Paper, Plan, RunRecord


class Dataset(BaseModel):
    """A fixed list of papers with the decisions people agreed on."""

    topic: str
    plan: Plan
    labels: dict[str, str]
    papers: list[Paper]


def load_dataset(path: Path) -> Dataset:
    dataset = Dataset.model_validate_json(path.read_text(encoding="utf-8"))
    if set(dataset.labels) != {p.id for p in dataset.papers}:
        raise ValueError(f"{path}: every paper needs exactly one label")
    return dataset


def overlap(sets: Iterable[set[str]]) -> float | None:
    """Mean pairwise Jaccard overlap. 1.0 means every run chose the same papers."""
    pairs = list(combinations(sets, 2))
    if not pairs:
        return None
    return mean(len(a & b) / len(a | b) if a | b else 1.0 for a, b in pairs)


def score(decisions: dict[str, str], labels: dict[str, str]) -> dict[str, float]:
    """Score one screening run. An unscreened paper counts as wrong."""
    should = {k for k, v in labels.items() if v == "include"}
    did = {k for k, v in decisions.items() if v == "include"}
    return {
        "screened": sum(k in decisions for k in labels) / len(labels),
        "agreement": sum(decisions.get(k) == v for k, v in labels.items()) / len(labels),
        "precision": len(should & did) / len(did) if did else 0.0,
        "recall": len(should & did) / len(should) if should else 1.0,
    }


def evaluate_screening(llm: LLM, dataset: Dataset, runs: int, batch_size: int = 10) -> dict:
    scores, chosen, all_decisions = [], [], []
    for _ in range(runs):
        found, _ = steps.screen(llm, dataset.topic, dataset.plan, dataset.papers, batch_size)
        decisions = {k: d.decision for k, d in found.items()}
        scores.append(score(decisions, dataset.labels))
        chosen.append({k for k, v in decisions.items() if v == "include"})
        all_decisions.append(decisions)
    used = llm.usage.get("screen", {})
    return {
        "model": llm.settings.model,
        "papers": len(dataset.papers),
        "runs": runs,
        **{name: round(mean(s[name] for s in scores), 3) for name in scores[0]},
        "overlap": _round(overlap(chosen)),
        "tokens_per_run": (used.get("input_tokens", 0) + used.get("output_tokens", 0)) // runs,
        "decisions": all_decisions,
    }


class KnownMistake(BaseModel):
    target: str  # a paper ID or "synthesis"
    quote: str  # words from the sentence that is wrong
    note: str


class ReviewedDraft(BaseModel):
    """A finished draft that was read against its abstracts."""

    name: str
    topic: str
    papers: list[Paper]
    draft: Draft
    mistakes: list[KnownMistake]
    clean: list[str]  # summaries in which that reading found no significant problem


class ReviewerDataset(BaseModel):
    cases: list[ReviewedDraft]


def evaluate_reviewer(llm: LLM, dataset: ReviewerDataset, runs: int) -> dict:
    """Check finished drafts again, and count the known mistakes caught and the good sentences flagged."""
    known = sum(len(c.mistakes) for c in dataset.cases)
    good = sum(len(sentences(c.draft.text(t))) for c in dataset.cases for t in c.clean)
    everything = sum(
        len(sentences(text))
        for c in dataset.cases
        for text in (*c.draft.summaries.values(), c.draft.synthesis)
    )
    caught, alarms, flagged, unjudged, details = [], [], [], [], []
    for _ in range(runs):
        cases = []
        for case in dataset.cases:
            targets = [p.id for p in case.papers] + ["synthesis"]
            found = steps.review(llm, case.topic, case.papers, case.draft, targets)
            hits = [
                any(i.target == m.target and m.quote in i.quote for i in found.issues) for m in case.mistakes
            ]
            cases.append(
                {
                    "name": case.name,
                    "caught": [m.quote for m, hit in zip(case.mistakes, hits, strict=True) if hit],
                    "missed": [m.quote for m, hit in zip(case.mistakes, hits, strict=True) if not hit],
                    "false_alarms": sum(i.target in case.clean for i in found.issues),
                    "unjudged": len(found.unjudged),
                    "flagged": [i.model_dump(include={"target", "quote", "problem"}) for i in found.issues],
                }
            )
        caught.append(sum(len(c["caught"]) for c in cases))
        alarms.append(sum(c["false_alarms"] for c in cases))
        flagged.append(sum(len(c["flagged"]) for c in cases))
        unjudged.append(sum(c["unjudged"] for c in cases))
        details.append(cases)
    used = llm.usage.get("review", {})
    return {
        "model": llm.settings.model,
        "runs": runs,
        "known_mistakes": known,
        "caught": round(mean(caught), 1),
        "good_sentences": good,
        "false_alarms": round(mean(alarms), 1),
        "all_sentences": everything,
        "flagged": round(mean(flagged), 1),
        "unjudged": round(mean(unjudged), 1),
        "tokens_per_run": (used.get("input_tokens", 0) + used.get("output_tokens", 0)) // runs,
        "details": details,
    }


def compare(records: list[RunRecord]) -> list[dict]:
    """One row per system, model and topic. Overlap is only defined within a row."""
    groups: dict[tuple[str, str, str], list[RunRecord]] = defaultdict(list)
    for record in records:
        groups[(record.system, record.model, record.topic)].append(record)
    rows = []
    for (system, model, topic), runs in groups.items():
        included = [{k for k, v in r.decisions.items() if v == "include"} for r in runs]
        rows.append(
            {
                "system": system,
                "model": model,
                "topic": topic,
                "runs": len(runs),
                "candidates": round(mean(len(r.candidates) for r in runs), 1),
                "screened": round(mean(_share_screened(r) for r in runs), 3),
                "included": round(mean(len(i) for i in included), 1),
                "overlap": _round(overlap(included)),
                "passed": sum(r.status == "passed" for r in runs),
                "tokens": round(mean(r.tokens for r in runs)),
                "seconds": round(mean(r.seconds for r in runs), 1),
            }
        )
    return rows


def table(rows: list[dict]) -> str:
    """A Markdown table."""
    if not rows:
        return ""
    names = list(rows[0])
    lines = ["| " + " | ".join(names) + " |", "|" + "---|" * len(names)]
    lines += ["| " + " | ".join("–" if r[n] is None else str(r[n]) for n in names) + " |" for r in rows]
    return "\n".join(lines)


def _share_screened(record: RunRecord) -> float:
    if not record.candidates:
        return 1.0
    return sum(c in record.decisions for c in record.candidates) / len(record.candidates)


def _round(value: float | None) -> float | None:
    return None if value is None else round(value, 3)
