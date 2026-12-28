# Literature Review Agent

Hundreds of AI papers appear on [arXiv](https://arxiv.org) every week. Give this tool a topic and a date range, and it finds the papers, picks the relevant ones, summarises them, checks its own summaries, and tells a beginner what to read first.

```
uv run python -m litreview review "LLM pretraining" --from 2026-08-31 --to 2026-09-04
```

**What you get**, from a real run of that command:

> ### REER-PT: Reverse-Engineered Reasoning for Perplexity-Guided Pre-training Data Augmentation
>
> [2608.30627](https://arxiv.org/abs/2608.30627v1) · 2026-08-31 · Haoran Que, Jiajun Shi, Ting Huang et al.
>
> **Theme:** Data curation and mixtures
> **Why it is included:** Pretraining data augmentation framework with controlled pretraining experiments from scratch.
>
> High-quality training data is becoming a bottleneck as language-model compute scales, and standard next-token prediction leaves the reasoning behind a continuation implicit. The authors introduce REER-PT, which finds continuations that are hard to predict but still inferable from context and inserts short reasoning annotations bridging the gap [...]

After the summaries come a comparison of the papers, a reading order with a reason for each step, and a list of what was left out. [Read the whole review](docs/example-review.md), exactly as the tool wrote it.

**Contents:** [Try it](#try-it) · [Settings](#settings) · [Other ways to use it](#other-ways-to-use-it) · [How it works](#how-it-works) · [Results](#results) · [What works and what doesn't](#what-works-and-what-doesnt)

## Try it

This takes about five minutes. You need a terminal and a free account with OpenRouter, a service that gives access to many AI models.

**1. Install uv**, which runs Python projects and downloads Python itself if you don't have it.

```
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS or Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then open a new terminal so it finds `uv`.

**2. Get this project.** Clone it, or choose **Code → Download ZIP** and unpack it. Open the terminal in its folder and run:

```
uv sync
```

**3. Get a free key** at [openrouter.ai/settings/keys](https://openrouter.ai/settings/keys). It works like a password for the AI model.

**4. Create your `.env` file.** This is a plain text file where the program looks for your key. Make it by copying the example:

```
cp env.example .env
```

Open `.env` in any text editor and replace the placeholder with your key:

```
LITREVIEW_PROVIDER=openrouter
OPENROUTER_API_KEY=your-openrouter-key
```

Those two lines are all you need. Everything else in the file already has a sensible default. Git ignores `.env`, so your key won't be uploaded with the code.

**5. Run a small review.**

```
uv run python -m litreview review "LLM pretraining" --from 2026-08-31 --to 2026-09-04 --max-candidates 30
```

Progress appears as it works, and then the review. It is also saved as `review.md` in a new folder under `runs/`. This small run makes roughly 15 requests to the model. Without `--max-candidates 30` it screens up to 200 papers and makes more, which matters because free models have a daily limit.

Now try your own topic and dates. A range of a few days to two weeks works well for a busy topic.

### If something goes wrong

| Message | What to do |
|---|---|
| `set OPENROUTER_API_KEY to use openrouter` | The key wasn't found. Check that the file is called exactly `.env` (Windows may hide a `.txt` ending) and that you are in the project folder. |
| `HTTP 401` | The key is wrong. Copy it again, without spaces. |
| `HTTP 429` | You reached the model's limit. Wait, or use another model. |
| `HTTP 404` | The free model may have been retired. Pick another from [this list](https://openrouter.ai/models?max_price=0) and add `LITREVIEW_MODEL=its-name` to `.env`. |
| `every arXiv search failed` | arXiv is busy. Try again in a few minutes. |
| **Provisional** at the top of a review | Not an error. The checks still had open problems after three rounds, and the review lists them. |

## Settings

### Use a different model

Any service with an OpenAI-compatible API works. Put one of these in `.env` instead of the two OpenRouter lines:

| Service | Lines in `.env` |
|---|---|
| DeepSeek (paid) | `LITREVIEW_PROVIDER=deepseek`<br>`DEEPSEEK_API_KEY=...` |
| [Ollama](https://ollama.com), on your own computer | `LITREVIEW_PROVIDER=ollama`<br>`LITREVIEW_MODEL=...` |
| Anything else | `LITREVIEW_PROVIDER=custom`<br>`LITREVIEW_BASE_URL=https://.../v1`<br>`LITREVIEW_MODEL=...`<br>`LITREVIEW_API_KEY=...` |

### Control how much it does

| In `.env` | Default | For one run | Meaning |
|---|---|---|---|
| `LITREVIEW_MAX_CANDIDATES` | 200 | `--max-candidates` | Most papers to screen |
| `LITREVIEW_MAX_PER_QUERY` | 200 | | Most results to read from each arXiv search |
| `LITREVIEW_MAX_PAPERS` | 12 | `--max-papers` | Most papers to summarise |
| `LITREVIEW_ROUNDS` | 3 | `--rounds` | Most rounds of writing and checking |
| `LITREVIEW_BATCH_SIZE` | 10 | | Papers judged in one request |
| `LITREVIEW_CONCURRENCY` | 4 for `deepseek`, otherwise 1 | | Screening and checking requests sent at the same time |
| `LITREVIEW_TIMEOUT` | 180 | | Seconds to wait for one reply |

If a setting appears in several places, a command-line flag wins, then a variable set in the terminal, then `.env`. [env.example](env.example) lists every setting.

Two more flags are useful. `--notes "only papers with experiments"` adds your own rule for what counts as relevant, and `--plan runs/<folder>/plan.json` repeats an earlier run with the same searches and rules.

## Other ways to use it

**In the browser.** Start the service, then open <http://127.0.0.1:8000/docs>:

```
uv run python -m litreview serve
```

Under `POST /reviews`, choose **Try it out** and send:

```json
{"topic": "LLM pretraining", "date_from": "2026-08-31", "date_to": "2026-09-04"}
```

Copy the `id` from the reply into `GET /reviews/{job_id}` to read the result. Set `LITREVIEW_API_TOKEN` in `.env` before letting other machines reach the service.

**In Dify.** [Dify](https://dify.ai) is a tool for building AI workflows by connecting boxes on a canvas. This repo includes a chat window for the service (`dify/frontend.yml`) and the whole pipeline rebuilt as a Dify workflow (`dify/native.yml`). The [Dify guide](docs/dify.md) explains how to host it, how its parts work, and when to choose it over code.

## How it works

```mermaid
flowchart LR
    A[Topic and dates] --> B[Plan]
    B --> P[Count matches]
    P -->|too many or none| B
    P --> C[Search arXiv]
    C --> D[Screen in batches]
    D -->|skipped papers| D
    D --> E[Write]
    E --> F[Check with code]
    F --> G[Check claims]
    G -->|only failed sections| E
    G -->|passed| H[Reading path]
```

AI models are good at judging and writing, but they skip items, invent details and lose track. So the model only judges and writes, and ordinary code does everything that has one right answer:

- **Titles, dates and links** are copied from arXiv. The model never writes them.
- **Every number** in a summary must appear in that paper's abstract, or the summary goes back to be fixed.
- **No paper is silently skipped.** Papers are screened ten at a time. Any the model leaves out are asked about again, and any still missing are named in the review.
- **A search that matches far too many papers**, or none, is rewritten before anything is screened.
- **Every sentence is checked** against the abstracts of the papers it is about. The model must give a verdict on each one, and code asks again if it skips any.
- **Approved text stays approved.** Only sections with problems are rewritten.

[docs/architecture.md](docs/architecture.md) covers each step and the reasons behind it.

<details>
<summary>What is in each folder</summary>

| Path | Contents |
|---|---|
| `src/litreview/` | The Python pipeline. Start with `pipeline.py` |
| `src/litreview/prompts/` | The five prompts. The Dify version shares all but the review prompt |
| `dify/` | The two Dify apps, and `build.py`, which generates them |
| `evaluation/` | Labelled papers and recorded runs |
| `tests/` | Tests that need no key |
| `docs/` | Architecture and the Dify guide |

</details>

## Results

The first two parts below are from the first version. [What changed after that](#second-version) comes last.

This project began as a Dify workflow that screened 90 papers in a single request. Its logs showed the problems this version sets out to fix.

| "LLM pretraining", 31 Aug to 4 Sep 2026 | Original workflow | This repo, first version |
|---|---|---|
| Runs | 4 | 3 |
| Model | qwen-max | deepseek-flash |
| Papers skipped in screening | 2 or 3 of 90, in 3 of the 4 runs | none, out of 108, 200 and 108 |
| Papers chosen in common between runs | 66% on average | 72% on average |
| Time | 264 s on average | 110 s on average |
| Tokens (text processed by the model) | 73,000 on average | 92,000 on average |

What these numbers do and don't show:

- **Skipped papers are fixed.** Every paper sent to screening got a decision.
- **Consistency depends on the search plan.** Two of the three runs wrote the same plan and then chose the same 15 papers. The third searched more widely, chose 23, and shared 14 with the others. To repeat a review with the same searches and rules, use `--plan`.
- **The time difference is not only due to the design**, because the models differ.
- **Passing the checks doesn't mean free of mistakes.** All three reviews passed, but reading them against the abstracts still turned up a mistake in each, always in the section comparing the papers. The [example review](docs/example-review.md) says one paper (2609.03355) is not about training from scratch, but the models it trains start from random weights.

On 12 papers labelled by hand, with screening rules written in advance, screening matched every label in three runs out of three. In the full reviews, where the model writes its own rules, it included four of the five papers labelled "include" every time and called the fifth borderline every time. The set is small, so this shows that the step works, not how well it does on every topic.

### On other topics

One run each on five topics chosen to test different things, all from September 2026:

| Topic | Found | Screened | Included | Summarised | What happened |
|---|---|---|---|---|---|
| [Evaluating retrieval-augmented generation](evaluation/topics/rag-evaluation/review.md) | 153 | 153 | 15 | 12 | Two misleading passages were spotted by the reviewer but only noted as minor |
| [Exoplanet atmospheres](evaluation/topics/exoplanet-atmospheres/review.md) | 156 | 156 | 47 | 12 | Works outside computer science, but 35 relevant papers were only listed |
| [Language models in classrooms](evaluation/topics/llms-in-classrooms/review.md) | 561 or more | 200 | 16 | 12 | The search was far too broad and missed relevant papers |
| [Sign language translation](evaluation/topics/sign-language-translation/review.md) | 23 | 23 | 7 | 7 | The best fit: a small topic, with every included paper summarised |
| [Medieval trade routes](evaluation/topics/medieval-trade-routes/review.md) | 0 | 0 | 0 | 0 | The search found nothing, and the tool said so instead of inventing a review |

The four written reviews took one to two minutes each. Their 43 summaries were compared with the abstracts: one was misleading, and one left out its paper's main conclusion. The section comparing the papers had a mistake in all four.

### Second version

Those results led to three changes. Two did what they were meant to, and one mostly didn't:

- **Checking the searches first worked.** For classrooms, the model's plan again had a search that was too broad (546 matches). It was rewritten, and the run found 98 papers and screened them all, instead of 200 out of 561 or more. Of six relevant papers missed before, it screened five and included three. It also lost three papers the first run had included, so it is better but not complete.
- **Listing the leftover papers worked.** The exoplanet review now names 29 more relevant papers, by theme and with a reason, at no extra cost.
- **Checking every sentence barely helped.** Tested on finished drafts with 8 known mistakes, it caught 1, the same one in both runs. It rarely objects to good text: 1 of 193 sentences. The model gives a verdict on every sentence, but approves most of the wrong ones too.

These are one run per topic, and two for the checker, all with `deepseek-flash`. A stronger reviewing model hasn't been tried. The new reviews are in [evaluation/second-version](evaluation/second-version).

[evaluation/README.md](evaluation/README.md) has the data, the definitions and each mistake. To measure it yourself:

```
uv run python -m litreview evaluate --runs 3
uv run python -m litreview evaluate-reviewer --runs 3
uv run python -m litreview compare "evaluation/original-runs/*.json" "runs/*/record.json"
```

To run the tests, which need no key and no internet:

```
uv run python -m pytest
```

They use a scripted model, and run both Dify apps in [graphon](https://github.com/langgenius/graphon), the engine Dify itself uses. Those need Python 3.12 or 3.13 and are skipped on 3.11.

## What works and what doesn't

This is based on all the runs above.

**What works**

- **Nothing is lost silently.** Every paper sent to screening got a decision, and the review lists what it left out.
- **Summaries of single papers are mostly reliable.** No significant problem was found in 41 of the 43 checked.
- **It isn't tied to AI topics.** Exoplanets worked with no changes.
- **It says when it finds nothing.**
- **It notices searches that are far too broad** and rewrites them before screening.

**What doesn't**

- **The section comparing the papers can't be trusted yet.** All seven first-version reviews had a mistake there. Often a real result is described as something it isn't, which checking numbers can't catch.
- **The reviewing model misses most subtle mistakes.** Making it judge every sentence caught only 1 of 8.
- **Everything depends on the search plan.** Counting matches catches a search that is too broad, but not one that is too narrow or misses a synonym.
- **Busy topics are cut short.** By default, at most 200 papers are screened and 12 summarised. The other relevant papers are only listed, with a reason for each.
- **It only sees arXiv, and only titles and abstracts.** Subjects that rarely publish there, such as history, law and most of medicine, are out of reach.

Use it to decide what to read, not as a substitute for reading or as a systematic review.

**What could come next**, most useful first:

1. Try a stronger or reasoning model for the checking step, since asking the same model more carefully wasn't enough.
2. Copy the two changes that worked into the Dify workflow.
3. Test on more labelled topics, with several runs each.
4. Add a second source, such as OpenAlex, for subjects outside arXiv.

## Background

This grew out of a group coursework project in Dify, built with three teammates at City University of Hong Kong. The code, prompts and Dify workflows here were written new for this repo. The original runs and the labelled papers used for evaluation come from that project.

[MIT licence](LICENSE). Thank you to arXiv for use of its open access interoperability.
