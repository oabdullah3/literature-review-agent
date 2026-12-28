# Evaluation data

**`llm-pretraining/dataset.json`**: 12 arXiv papers from 31 August to 4 September 2026, each labelled include, borderline or exclude for the topic "LLM pretraining". The labels come from the group project this repo grew out of. The screening rules in the file were rewritten for this repo. With 12 papers, one changed decision moves agreement by 8 points, so treat small differences as noise.

**`original-runs/`**: the screening decisions of four logged runs of the original Dify workflow, which judged all 90 papers in one model call. Things to know when reading them:

- The workflow was being tuned between runs, so the four runs did not have identical settings. Run 3 used a lower temperature, and run 4 was the final version.
- Decisions are matched against the 90 papers that were retrieved. In run 2 the model also returned an ID that was not among them, which is left out here.
- Run 3's review status is inferred from its answer, which carried no "provisional" label. Its review log was not saved.

**`new-runs/`**: this repo's first version with `deepseek-flash`, on 28 December 2026.

- `review-1.json` is one full review with an earlier version, which screened at most 100 papers. 76 more were found and not screened. It ended as provisional. The reviewer step was changed and the limit raised to 200 afterwards, so it is not counted in the main README's results.
- `review-2.json`, `review-3.json` and `review-4.json` are three full reviews with that limit and reviewer. All three passed, after one, two and three rounds. The text of the last one is in [review-4.md](new-runs/review-4.md).
- `screening-3-runs.json` is the screening step alone, three times over the 12 labelled papers.

Things to know when reading those three reviews:

- The model writes a new search plan for each run. `review-2` and `review-4` wrote the same one, found the same 108 papers, gave 107 of them the same decision and included the same 15. `review-3` searched more widely and found 301 papers, of which 200 were screened and 23 included.
- The overlap of 0.722 is therefore an average: 1.0 between `review-2` and `review-4`, and 0.583 between `review-3` and each of them. The four original runs all judged the same 90 papers, so the two overlap figures are not a like-for-like comparison.
- Some of the 12 labelled papers were not found by the searches. Of those that were, 7 of 9, 6 of 10 and 7 of 9 got the same decision as the label (`review-2` to `review-4` in order). 2609.01151 is labelled include and came out borderline in all three.
- Each review contains at least one mistake that the checks missed, in the section comparing the papers. `review-2` wrote that 2609.01431 reports "savings of less than one-tenth of the conventional budget", but it uses less than one-tenth. `review-3` wrote that 2609.03151 cuts communication cost by up to 1.17-1.31x, but that figure is for training time. `review-4` wrote that 2609.03355 "addresses distillation rather than pre-training from scratch", but its student models start from random weights.

To reproduce the figures:

```
uv run python -m litreview compare "evaluation/original-runs/*.json" "evaluation/new-runs/review-[2-4].json"
```

## Other topics

**`topics/`**: one review on each of five other topics, with the same model and version on the same day. Each folder has the review as the tool wrote it, the search plan and the decisions.

| Topic | Found | Screened | Included | Summarised | What happened |
|---|---|---|---|---|---|
| [Evaluating retrieval-augmented generation](topics/rag-evaluation/review.md) | 153 | 153 | 15 | 12 | Two misleading passages were spotted by the reviewer but only noted as minor |
| [Exoplanet atmospheres](topics/exoplanet-atmospheres/review.md) | 156 | 156 | 47 | 12 | Works outside computer science, but 35 relevant papers were only listed |
| [Language models in classrooms](topics/llms-in-classrooms/review.md) | 561 or more | 200 | 16 | 12 | The search was far too broad and missed relevant papers |
| [Sign language translation](topics/sign-language-translation/review.md) | 23 | 23 | 7 | 7 | The best fit: a small topic, with every included paper summarised |
| [Medieval trade routes](topics/medieval-trade-routes/review.md) | 0 | 0 | 0 | 0 | The search found nothing, and the tool said so instead of inventing a review |

The four written reviews took one to two minutes each. Of their 43 summaries, one was misleading and one left out its paper's main conclusion. The comparison section had a mistake in all four.

The four written reviews were read once against the abstracts, by an AI assistant and not by an expert in each field, so there may be more mistakes than these:

| Review | Mistake | Did the tool's reviewer notice? |
|---|---|---|
| `rag-evaluation` | The summary of 2609.14762 says a method improved results "for both models" after naming two models. The paper means two others | Yes, called minor and left in |
| `rag-evaluation` | The comparison sets a speed and energy benefit of reranking (2609.05760) against a loss in search quality (2609.03654), as if both measured the same thing | Yes, called minor and left in |
| `exoplanet-atmospheres` | The comparison says 2609.26874 needs longer-wavelength observations to separate heat from reflected light. That paper separates a thick atmosphere from a reflective planet, using visible light | No |
| `exoplanet-atmospheres` | The summary of 2609.10719 leaves out the paper's main conclusion, that WASP-43b has a hot, deep atmosphere and a cloud-free dayside | No. The reviewer is told not to report omissions |
| `llms-in-classrooms` | The comparison lists 2609.14789 among studies that evaluate tutors "rather than deploying them". It was a trial with students in English schools | No |
| `sign-language-translation` | The comparison refers to quality losses reported by 2609.02796, whose abstract reports none | No |

In `llms-in-classrooms`, two of the four searches matched 2,293 and 3,039 papers, and only the first 200 of each were read. A search that combined language models with education found 78 papers, of which this run screened 30. Most of the other 48 are off topic, but judging by their titles at least six are relevant: 2609.12949, 2611.18609, 2609.06315, 2609.05143, 2609.00584 and 2609.03857.

## The claim check

**`reviewer/dataset.json`**: the drafts of those seven reviews, for testing the claim check on its own. It marks 8 sentences known to be wrong, and 41 summaries in which no significant problem was found. `evaluate-reviewer` checks the drafts again and counts how many of the 8 it catches and how many sentences in the 41 good summaries it flags.

- The earlier reviewer let all 8 through, because these are the mistakes left in finished reviews. That makes 0 of 8 its score by definition, and not a fair measure of how often it caught mistakes.
- A flagged sentence in a "good" summary may be a small real inaccuracy, so read the saved reasons before calling it a false alarm.
- With 8 mistakes, one more or less is 13 points. Treat small differences as noise.

**`reviewer/result-deepseek-flash.json`**: the second version's checker, run twice over those drafts.

- It caught 1 of 8 both times, the one in `exoplanet-atmospheres`, and flagged 1 of the 193 sentences in good summaries. That flag was wrong: the reason it gave agrees with the sentence.
- It also flagged six or seven other sentences per run, all in the comparison sections. At least two are real problems that hadn't been marked, such as 2609.03355 being grouped under "evaluation and reproducibility". At least three are wrong, two of them because a sentence about the whole review is checked with only the papers its own paragraph cites.

## Second version

**`second-version/`**: two of the five topics again, after the search and checking changes.

| Topic | Version | Found | Screened | Included | Tokens | Seconds |
|---|---|---|---|---|---|---|
| `llms-in-classrooms` | first | 561 or more | 200 | 16 | 101,519 | 122 |
| `llms-in-classrooms` | second | 98 | 98 | 14 | 92,730 | 124 |
| `exoplanet-atmospheres` | first | 156 | 156 | 47 | 98,409 | 102 |
| `exoplanet-atmospheres` | second | 135 | 135 | 41 | 103,375 | 141 |

- Both versions included 9 of the same classroom papers and 39 of the same exoplanet papers.
- Of the six classroom papers listed above as missed, the second run included 2609.12949, 2609.05143 and 2609.00584, called 2611.18609 and 2609.03857 borderline, and never found 2609.06315. It also never found 2609.06212, 2609.05346 and 2609.06095, which the first run had included.
- Read against the abstracts, the two new comparison sections have no mistake as clear as those in the table above, but each has a weak sentence. One calls it a disagreement that two different planets differ in cloud cover. With only two reviews and a checker that catches little, this may be chance.

Titles, abstracts and other metadata come from arXiv, which releases them under CC0.

## Measures

| Name | Meaning |
|---|---|
| screened | Share of papers that got a valid decision |
| agreement | Share of papers with the same decision as the label. An unscreened paper counts as wrong |
| precision, recall | For "include" against the labels |
| overlap | Mean pairwise Jaccard overlap of the included papers across runs. 1.0 means every run chose the same papers |
