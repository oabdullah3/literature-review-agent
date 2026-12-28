# Architecture

```mermaid
flowchart LR
    A[Topic and dates] --> B[Plan<br/>model]
    B --> C[Search arXiv<br/>code]
    C --> D[Screen in batches<br/>model]
    D -->|skipped papers| D
    D --> E[Write<br/>model]
    E --> F[Check numbers<br/>and citations<br/>code]
    F --> G[Check claims<br/>model]
    G -->|only failed sections| E
    G -->|passed| H[Reading path<br/>model]
    H --> I[Assemble<br/>code]
```

The rule behind the design: **the model judges and writes, and code does everything that has one right answer.**

## What each step does

| Step | File | Details |
|---|---|---|
| Plan | `steps.py`, `arxiv.py` | The model proposes search terms and screening rules. Code turns the terms into arXiv syntax and adds the date filter, so a malformed query or a lost filter can't happen. |
| Search | `arxiv.py` | One request every three seconds, as arXiv asks. Results are merged, and the first-submission date is checked again on every paper. If one search fails the run continues and says so. |
| Screen | `steps.py` | Ten papers per call. A decision counts only if it is complete and names a paper from that batch. Papers without one are asked about again, up to three passes in total, and any still missing are listed in the review. |
| Write | `steps.py` | The model returns summaries and a comparison as JSON. It never writes titles, dates or links. |
| Check with code | `checks.py` | Every number in a summary must appear in that paper's abstract. The comparison must cite every reviewed paper and no other. |
| Check claims | `steps.py` | A second call looks for claims the abstracts don't support. Each complaint must quote the draft and end in a verdict: wrong, minor or fine. Only "wrong" sends a section back. Minor points are listed at the end of the review, and the rest are dropped. |
| Revise | `pipeline.py` | Only sections with problems are rewritten, for at most three rounds. If problems remain, the review is marked provisional and lists them. |
| Reading path | `steps.py` | Accepted only if it contains every reviewed paper exactly once. |

## Why it is built this way

These choices answer problems seen in the original Dify project's logged runs and experiments.

| What went wrong | What this version does |
|---|---|
| One call for 90 papers skipped 2 or 3 of them in three of four runs | Small batches, with a check for missing papers and a retry |
| One run returned a paper ID that was not in the search results | Decisions about unknown IDs are ignored |
| The reviewer's mistaken feedback made good drafts worse | Complaints must quote the draft, and sections that passed are locked |
| In one run the reviewer called its search tool with an invalid setting, and the review never passed | Dates and links are copied from arXiv's records, so the reviewer needs no tool |
| The topic and dates were written into prompts and code | Both are inputs, and the screening rules are planned for each topic |

## Limits

- It reads titles and abstracts, never full papers.
- arXiv keyword search misses papers that describe the topic in other words.
- The number check catches invented figures. It does not catch a real figure used in the wrong context; that is left to the model reviewer, which can miss things.
- Code guarantees that each paper is screened or reported, but not that the decision is right. The evaluation set measures that, and it is small.
- The API keeps jobs in memory, so a restart loses them. It is meant for one user.
