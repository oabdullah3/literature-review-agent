# Evaluation data

**`llm-pretraining/dataset.json`**: 12 arXiv papers from 31 August to 4 September 2026, each labelled include, borderline or exclude for the topic "LLM pretraining". The labels come from the group project this repo grew out of. The screening rules in the file were rewritten for this repo. With 12 papers, one changed decision moves agreement by 8 points, so treat small differences as noise.

**`original-runs/`**: the screening decisions of four logged runs of the original Dify workflow, which judged all 90 papers in one model call. Things to know when reading them:

- The workflow was being tuned between runs, so the four runs did not have identical settings. Run 3 used a lower temperature, and run 4 was the final version.
- Decisions are matched against the 90 papers that were retrieved. In run 2 the model also returned an ID that was not among them, which is left out here.
- Run 3's review status is inferred from its answer, which carried no "provisional" label. Its review log was not saved.

**`new-runs/`**: this version with `deepseek-flash`, on 28 December 2026.

- `review-1.json` is one full review with an earlier version, which screened at most 100 papers. 76 more were found and not screened. It ended as provisional. The reviewer step was changed and the limit raised to 200 afterwards, so it is not counted in the main README's results.
- `review-2.json`, `review-3.json` and `review-4.json` are three full reviews with the current version. All three passed, after one, two and three rounds. `review-4.json` belongs to the [example review](../docs/example-review.md).
- `screening-3-runs.json` is the screening step alone, three times over the 12 labelled papers.

Things to know when reading the three current reviews:

- The model writes a new search plan for each run. `review-2` and `review-4` wrote the same one, found the same 108 papers, gave 107 of them the same decision and included the same 15. `review-3` searched more widely and found 301 papers, of which 200 were screened and 23 included.
- The overlap of 0.722 is therefore an average: 1.0 between `review-2` and `review-4`, and 0.583 between `review-3` and each of them. The four original runs all judged the same 90 papers, so the two overlap figures are not a like-for-like comparison.
- Some of the 12 labelled papers were not found by the searches. Of those that were, 7 of 9, 6 of 10 and 7 of 9 got the same decision as the label (`review-2` to `review-4` in order). 2609.01151 is labelled include and came out borderline in all three.
- Each review contains at least one mistake that the checks missed, in the section comparing the papers. `review-2` wrote that 2609.01431 reports "savings of less than one-tenth of the conventional budget", but it uses less than one-tenth. `review-3` wrote that 2609.03151 cuts communication cost by up to 1.17-1.31x, but that figure is for training time. `review-4` wrote that 2609.03355 "addresses distillation rather than pre-training from scratch", but its student models start from random weights.

To reproduce the figures:

```
uv run python -m litreview compare "evaluation/original-runs/*.json" "evaluation/new-runs/review-[2-4].json"
```

Titles, abstracts and other metadata come from arXiv, which releases them under CC0.

## Measures

| Name | Meaning |
|---|---|
| screened | Share of papers that got a valid decision |
| agreement | Share of papers with the same decision as the label. An unscreened paper counts as wrong |
| precision, recall | For "include" against the labels |
| overlap | Mean pairwise Jaccard overlap of the included papers across runs. 1.0 means every run chose the same papers |
