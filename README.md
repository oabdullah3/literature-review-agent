# Literature Review Agent

Hundreds of papers appear on [arXiv](https://arxiv.org) every day. Give this tool a topic and a date range, and it finds the papers, picks the relevant ones, summarises them, checks its own work, and tells a beginner what to read first.

```
uv run python -m litreview review "exoplanet atmospheres" --from 2026-09-01 --to 2026-09-30
```

- **Nothing gets skipped.** All 1,281 papers sent to screening across 11 recorded runs got a decision. The Dify workflow this project grew out of missed 2 or 3 of 90 in three of its four runs.
- **Reliable summaries.** 41 of 43 had no significant problem when read against the papers' abstracts.
- **Works beyond AI.** The same code reviewed exoplanets, classroom teaching and sign language with no changes.
- **Your choice of model.** It is set up for free OpenRouter models, DeepSeek, a model on your own computer, or any OpenAI-compatible service. The results here use deepseek-flash.
- **Three ways to use it.** Command line, web API, or [Dify](docs/dify.md), a visual workflow builder.
- **Tested and measured.** 126 automated tests that need no API key, and an [evaluation](evaluation/README.md) with every recorded run included.

**What you get**, from a real run of that command, which took 2 minutes 21 seconds:

> ### Interplanetary Dust Ablation Seeds Silicate Clouds in Exoplanet Atmospheres
>
> [2609.08960](https://arxiv.org/abs/2609.08960v1) · 2026-09-08 · Sven Kiefer, Gregory J. Gosselin, Caroline V. Morley et al.
>
> **Theme:** Clouds, hazes, and aerosols
>
> Interplanetary dust particles (IDPs) are small solid grains drifting through planetary systems; in the Solar System they strike Earth at roughly 100 tonnes per day and ablate (burn up) in the upper atmosphere, seeding clouds. [...] Most notably, the dust can produce observable silicate absorption features in colder planets where silicate clouds would otherwise not be observable [...]

After the summaries come a comparison of the papers, a reading order with a reason for each step, and a list of what was left out. [Read the whole review](evaluation/second-version/exoplanet-atmospheres/review.md), exactly as the tool wrote it.

**Contents:** [Try it](#try-it) · [Settings](#settings) · [Other ways to use it](#other-ways-to-use-it) · [How it works](#how-it-works) · [Results](#results) · [Limits and next steps](#limits-and-next-steps)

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
- **Every sentence gets a second look** against the abstracts of the papers it is about, and code asks again if the model skips any. This is the weakest check: it still misses [most subtle mistakes](#results).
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

Compared with the original Dify workflow, on "LLM pretraining" from 31 August to 4 September 2026:

| | Original workflow (4 runs) | This repo (3 runs) |
|---|---|---|
| Papers skipped in screening | 2 or 3 of 90, in 3 runs | **none**, out of 108, 200 and 108 |
| Average time | 264 s | **110 s** |
| Papers chosen in common between runs | 66% | 72% |
| Average tokens (text processed by the model) | **73,000** | 92,000 |

The original used qwen-max and this repo used deepseek-flash, so part of the time difference comes from the model.

**What works well**

- **Screening.** On 12 papers labelled by hand, with rules written in advance, it matched every label in three runs out of three. The set is small, so this is a good sign and not proof.
- **Summaries.** Of 43 compared with their abstracts by an AI assistant, one was misleading and one left out the paper's main conclusion.
- **Honest output.** When a search for medieval trade routes found nothing, it said so instead of inventing a review.

**What testing it on new topics improved**

The first version was tried on [five other topics](evaluation/README.md#other-topics), and the problems that showed up were worked on next:

| Problem found | Change | Result |
|---|---|---|
| One search was so broad that 361 or more papers went unscreened | Count the matches first, and rewrite searches that are too broad | **Fixed in the rerun:** all 98 papers found were screened |
| 35 relevant papers were listed only as ID numbers | List them by theme, with a reason for each | **Fixed**, with no extra model calls |
| Some wrong claims passed the review step | Require a verdict on every sentence | **Not solved yet:** it caught 1 of 8 known mistakes, and wrongly flagged 1 of 193 good sentences |

The last result is the most useful one. Asking the same model to check more carefully wasn't enough, so the next thing to try is a stronger model for that step.

[evaluation/README.md](evaluation/README.md) has every run, each mistake found, and how the numbers are defined. To measure it yourself:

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

## Limits and next steps

Use it to decide what to read, not as a substitute for reading or as a systematic review.

| Limit today | Next step |
|---|---|
| The section comparing the papers needs care. All seven first-version reviews had a mistake there | Try a stronger or reasoning model for the checking step |
| Results depend on the search plan, which can still miss a synonym | Test on more labelled topics, with several runs each |
| It only sees arXiv, so it can't cover subjects such as history, law or most of medicine | Add a second source, such as OpenAlex |
| The Dify workflow doesn't have the two newer changes that worked | Copy them over |
| By default it screens at most 200 papers and summarises 12 | Both limits can be [raised](#control-how-much-it-does) |
| It reads titles and abstracts, not full papers | |

## Background

This grew out of a group coursework project in Dify, built with three teammates at City University of Hong Kong. The code, prompts and Dify workflows here were written new for this repo. The original runs and the labelled papers used for evaluation come from that project.

[MIT licence](LICENSE). Thank you to arXiv for use of its open access interoperability.
