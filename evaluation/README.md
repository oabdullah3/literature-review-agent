# Evaluation data

**`llm-pretraining/dataset.json`**: 12 arXiv papers from 31 August to 4 September 2026, each labelled include, borderline or exclude for the topic "LLM pretraining". The labels come from the group project this repo grew out of. The screening rules in the file were rewritten for this repo. With 12 papers, one changed decision moves agreement by 8 points, so treat small differences as noise.

**`original-runs/`**: the screening decisions of four logged runs of the original Dify workflow, which judged all 90 papers in one model call. Things to know when reading them:

- The workflow was being tuned between runs, so the four runs did not have identical settings. Run 3 used a lower temperature, and run 4 was the final version.
- Decisions are matched against the 90 papers that were retrieved. In run 2 the model also returned an ID that was not among them, which is left out here.
- Run 3's review status is inferred from its answer, which carried no "provisional" label. Its review log was not saved.

**`new-runs/`**: this version with `deepseek-flash`, on 28 December 2026.

- `review-1.json` is one full review, with the limit of 100 papers that applied then. 76 more papers were found and not screened. It ended as provisional. The reviewer step was changed afterwards.
- `screening-3-runs.json` is the screening step alone, three times over the 12 labelled papers.

Titles, abstracts and other metadata come from arXiv, which releases them under CC0.

## Measures

| Name | Meaning |
|---|---|
| screened | Share of papers that got a valid decision |
| agreement | Share of papers with the same decision as the label. An unscreened paper counts as wrong |
| precision, recall | For "include" against the labels |
| overlap | Mean pairwise Jaccard overlap of the included papers across runs. 1.0 means every run chose the same papers |
