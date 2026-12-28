from pathlib import Path

import pytest
from conftest import verdicts

from litreview.evaluate import (
    ReviewerDataset,
    compare,
    evaluate_reviewer,
    evaluate_screening,
    load_dataset,
    overlap,
    score,
    table,
)
from litreview.models import RunRecord

ROOT = Path(__file__).parents[1]


def test_overlap():
    assert overlap([{1, 2}, {1, 2}]) == 1.0
    assert overlap([{1, 2}, {2, 3}]) == pytest.approx(1 / 3)
    assert overlap([{1}]) is None
    assert overlap([set(), set()]) == 1.0


def test_score_counts_unscreened_papers_as_wrong():
    result = score(
        {"a": "include", "b": "include"}, {"a": "include", "b": "exclude", "c": "include", "d": "exclude"}
    )
    assert result == {"screened": 0.5, "agreement": 0.25, "precision": 0.5, "recall": 0.5}


def test_shipped_dataset_can_be_evaluated(llm):
    dataset = load_dataset(ROOT / "evaluation/llm-pretraining/dataset.json")
    result = evaluate_screening(llm, dataset, runs=2)
    assert (result["papers"], result["screened"], result["overlap"]) == (12, 1.0, 1.0)


def test_shipped_baseline_numbers():
    """The README quotes these. If the data or the measures change, the README has to as well."""
    files = sorted((ROOT / "evaluation/original-runs").glob("*.json"))
    [row] = compare([RunRecord.model_validate_json(f.read_text(encoding="utf-8")) for f in files])
    assert (row["runs"], row["candidates"], row["screened"], row["overlap"]) == (4, 90, 0.981, 0.659)
    assert "| original-dify |" in table([row])


def test_shipped_reviewer_dataset(model, llm):
    text = (ROOT / "evaluation/reviewer/dataset.json").read_text(encoding="utf-8")
    dataset = ReviewerDataset.model_validate_json(text)
    for case in dataset.cases:
        assert all(m.quote in case.draft.text(m.target) for m in case.mistakes)
    approves = evaluate_reviewer(llm, dataset, runs=1)
    assert (approves["known_mistakes"], approves["caught"], approves["false_alarms"]) == (8, 0, 0)
    model.overrides["review"] = lambda prompt, call: verdicts(prompt, wrong=" ")  # flags every sentence
    flags = evaluate_reviewer(llm, dataset, runs=1)
    assert (flags["caught"], flags["unjudged"]) == (8, 0)
    assert flags["false_alarms"] == flags["good_sentences"] and flags["flagged"] == flags["all_sentences"]
