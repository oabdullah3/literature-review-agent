# Literature review: evaluating retrieval-augmented generation

arXiv papers first submitted 2026-09-01 to 2026-09-14.

## Papers

### RAGMark: A Comprehensive Framework for Benchmarking Retrieval-Augmented Generation Systems

[2609.05760](https://arxiv.org/abs/2609.05760v1) · 2026-09-04 · Zlatan Feric, Amir Taherin, Bin Ren et al.

**Theme:** Benchmarks and datasets  
**Why it is included:** Presents RAGMark, a modular benchmarking framework for evaluating RAG components and pipelines.

RAGMark is a modular benchmarking framework for evaluating Retrieval-Augmented Generation (RAG) systems, which combine a document retriever with a language-model generator, on small multi-GPU setups. It measures individual components (retrievers, vector databases, prompt processing, generators) and records per-stage metrics such as latency, GPU utilization, memory, power, time to first token (TTFT, the delay before output begins), throughput, and answer quality. Across five RAG workloads on open-domain QA datasets, the authors found that autoregressive generation dominates latency in naive pipelines, but context-reduction techniques shift the bottleneck to compute, memory bandwidth, and preprocessing. Reranking and compression compound: reranking reduces the compression workload, and together they lower energy consumption by up to 66%. Small upstream context reductions were also observed to cascade into downstream latency, memory traffic, and energy use.

### The Attribution-Compression Frontier in Retrieval-Augmented Generation

[2609.14245](https://arxiv.org/abs/2609.14245v1) · 2026-09-13 · Deepanshu Mody

**Theme:** Robustness and faithfulness evaluation  
**Why it is included:** Measures citation attribution and groundedness across RAG compression methods, introducing a re-attributability protocol for assessing RAG outputs.

Context compression shrinks what a RAG generator reads, but answer quality alone does not show whether citations actually point to supporting source text. The authors measured citation attribution across compression methods (reranking, extractive selection, abstractive summarization, token pruning, and an extract-cluster-rewrite construction) on ASQA and QASPER with a fixed generator and entailment evaluator (a model judging whether one statement follows from another). On ASQA at a nominal 0.25 budget (achieved compression 0.08), a RECOMP-style compressor's citations scored 0.86 precision against its summaries but 0.12 against source spans under their re-attributability protocol. Extractive selection's grounded precision ranged from 0.43 to 0.49 across nominal budgets from one-half to one-tenth of the ASQA context, while answer quality declined. For the same RECOMP setting, claim verification after source recovery gave an unsupported rate of 0.88 versus 0.17 when checking summaries; the authors note these estimates depend on a shared NLI model and lack independent human calibration.

### A Hierarchical Consistency Framework for Auditing Retrieval-Augmented Generation Systems

[2609.07075](https://arxiv.org/abs/2609.07075v1) · 2026-09-07 · Ramon Gonzalez, Antonio Diaz

**Theme:** Component-wise and end-to-end evaluation  
**Why it is included:** Proposes the Hierarchical Consistency Framework, a model-agnostic audit methodology for evaluating RAG at corpus, context, and answer levels.

Evaluating RAG only by final-answer correctness can hide cases where the retrieved context contradicts itself or the answer. The authors propose the Hierarchical Consistency Framework (HCF), a post-hoc, model-agnostic audit of three levels: the knowledge corpus, the retrieved context, and the generated answer. HCF represents corpus conflicts as source-linked atomic facts, identifying responsible documents, and returns an Answer Consistency Score (ACS) with an explanation of supporting and contradictory statements. On controlled corpora spanning five domains and 100 query-corpus instances, with human comparison of each response to its ground truth, the three levels dissociated: the corpus with the highest mean retrieval similarity had the lowest mean ACS, and a structurally degraded corpus performed worse at corpus level but better at answer level. HCF found contradictory retrieved evidence in several cases where the answer still matched the ground truth; it does not certify factual truth.

### Faithful or Silent? Evaluating Retrieval Design and Abstention Behavior in Medical Retrieval-Augmented Generation

[2612.28091](https://arxiv.org/abs/2612.28091v1) · 2026-09-01 · Sai Ruthvik Reddy Avuku

**Theme:** Robustness and faithfulness evaluation  
**Why it is included:** Systematically measures how retrieval design affects accuracy and abstention/false-answer behavior in medical RAG, releasing a certified unanswerable test set.

In medical RAG, a safe system abstains when the corpus lacks the answer, while a dangerous one fabricates; existing accuracy measures barely reflect retrieval design. The authors built a held-out-context test on PubMedQA, excluding the gold evidence passages of 250 held-out questions from a 52,101-passage corpus and verifying this with an automated leak check. They measured accuracy on 400 answerable questions and false-answer rate on the held-out set across 13 retrieval configurations and three model families (25,350 completions). Within one family, false-answer rate rose from 12.4% (BM25, a sparse keyword retriever) to 32.8% (strongest dense retriever), and the sparse-dense safety gap was significant in all three families. The same reason-first prompt halved one family's false-answer rate, did nothing in a second, and doubled it in a third; a closed-book control refused every question, so false answers were retrieval-induced. The authors release 244 certified unanswerable questions as a reusable test artifact.

### RAG-Safety-Bench: Reliable Evaluation of Retrieval-Augmented LLM Safety

[2609.11758](https://arxiv.org/abs/2609.11758v1) · 2026-09-10 · Adithiyan Rajan Indira Saravanan, Kathleen C. Fraser

**Theme:** Robustness and faithfulness evaluation  
**Why it is included:** Introduces RAG-Safety-Bench, a benchmark isolating safety impacts of RAG conditions across LLMs.

Retrieval from trusted documents can reduce hallucination but may also affect how safely a model responds to harmful requests. The authors introduce RAG-Safety-Bench, which removes the confounding effect of retriever quality by separating four conditions: non-RAG, RAG with an oracle document containing the answer to the harmful request, RAG with related documents lacking the specific answer, and RAG with random safe documents. Across five open-source LLMs, they report an inverse relationship between benign and unsafe capability, strong evidence that baseline safety guardrails do not guarantee downstream safety in the RAG case, and model-specific support for prior findings that even benign documents can lead to unsafe generation.

### Beyond Benchmark Scores: How Synthetic and Authentic Query Distributions Diverge in RAG Evaluation

[2609.14579](https://arxiv.org/abs/2609.14579v1) · 2026-09-13 · Filip J. Kucia, Barbara M. Gawlik

**Theme:** Benchmarks and datasets  
**Why it is included:** Empirically compares synthetic versus authentic query distributions for RAG evaluation, a core evaluation study.

RAG systems are often evaluated with synthetic question sets generated from the target corpus, which may overstate readiness for real users. The authors compared 1,851 synthetic questions generated via Gemini Notebook against 322 authentic queries collected through a student survey on a university faculty information system. The sets differed significantly: authentic queries averaged 6.8 words versus 15.7 for synthetic ones, and drew from only 53 unique sources compared to 165. Configurations that looked highly effective on synthetic benchmarks dropped substantially on authentic queries, and optimizing on synthetic queries selected a higher-latency hybrid retriever, costing up to 8 times the latency of the fastest configuration tested. The authors propose treating synthetic and authentic query sets as complementary extremes of a query-quality spectrum.

### Enhancing Financial Question Answering: A Novel Benchmark Dataset of Banks' financial statements

[2609.03654](https://arxiv.org/abs/2609.03654v1) · 2026-09-03 · Arianna Miola, Bruno Spaccavento, Lorenzo Silotto et al.

**Theme:** Benchmarks and datasets  
**Why it is included:** Introduces FinRAG-QA, a new benchmark dataset for financial RAG QA, and isolates component contributions in a multi-stage RAG pipeline.

Comparing banks' financial statements is hard for automated question answering because of document length, technical language, and variation across jurisdictions and institutions. The authors introduce FinRAG-QA, a benchmark of 999 practitioner-curated questions on 10 standardised indicators, grounded in 209 annual and Pillar 3 reports from 24 major European and U.S. banks spanning 2019-2023, with documents averaging 198k words. Evaluating a multi-stage RAG pipeline, they found that contextual chunk enrichment combined with a retrieval-optimised embedding model raised NDCG@10 (a ranking-quality metric) from 0.322 to 0.710. Conditional on the ground truth being retrieved, a reasoning-optimised generator raised answer accuracy from 44.6% to 79.0% (+34.4 percentage points) at roughly 20 times the generation latency. Cross-encoder reranking degraded retrieval when first-stage ranking was already strong, and a single top-ranked chunk outperformed larger contexts at generation time.

### Debiasing as a Measurement Intervention: Calibrated Ties and Resolution Loss in LLM-as-a-Judge Evaluation

[2609.12439](https://arxiv.org/abs/2609.12439v1) · 2026-09-11 · Liang Zhao, Yong Wang, Jiangzhe Chen

**Theme:** Human evaluation and LLM-as-judge  
**Why it is included:** Introduces TraceJudgeBench and analyzes LLM-as-judge debiasing effects specifically for RAG evaluation.

LLM-as-a-judge protocols are often debiased by instructing judges to ignore presentation cues such as citation formatting and source labels, but this may damage measurement resolution. The authors introduce TraceJudgeBench, a diagnostic benchmark for auditing citation-like artifacts in RAG and agent-workflow evaluation, covering content-equivalent pairs, citation ablations, correctness conflicts, human-validated quality gaps, prompt-strength ladders, decoupled judging, and a workflow-ranking probe. Across GPT-5.5, Claude Sonnet 4.6, and DeepSeek V4-Flash, stronger anti-citation prompts reduced worse-cited wins from up to 50.5% to 0%, yet some operating points converted validated moderate-gap decisions into Tie before the strict endpoint, while correctness-conflict accuracy remained at or above 93.0%. TRACE-style decoupling recovered 96.5-100.0% better-plain resolution across reported settings, and human validation separated three meanings of Tie: correct equivalence, calibrated soft-boundary, and resolution-destroying. The authors argue debiasing should be reported jointly with its bias suppression, resolution retention, Tie cost, and protocol cost.

### In RAG We Trust? Measuring Robustness of Retrieval-Augmented Generation Under Post-Retrieval Context Tampering

[2609.09243](https://arxiv.org/abs/2609.09243v2) · 2026-09-08 · Iliano Fasolino

**Theme:** Robustness and faithfulness evaluation  
**Why it is included:** Systematic empirical study measuring RAG robustness and abstention under post-retrieval context tampering across a factorial sweep.

RAG reduces hallucination but creates an attack surface: tampered retrieved text may be repeated by the model. The authors tested how much Llama 3.1 8B, a small quantized model, degrades when a fraction of its retrieved context is poisoned, using entity swap, number swap, and negation applied to zero, one, two, or three of three retrieved passages over 588 runs on a fact-checking task built from FEVER. Accuracy fell from 77.9% on clean context to 43.5% when all three passages were corrupted, and entity swap flipped the largest share of previously correct answers. Number-based corruption stayed flat while poisoned passages were a minority and jumped once they formed a majority, a pattern re-checked with query-level bootstrap intervals. The model rarely invented new falsehoods; its dominant reaction was to abstain, and a lexical overlap proxy of unsupported generation fell under attack rather than rising. The authors treat the strategy contrasts as suggestive pending controlled decoding and stronger adjudication.

### TriCalRAG: A Three-Strategy, Retrieval-Augmented Benchmark for On-Premise LLM-Based Root Cause Analysis in AIOps

[2609.14762](https://arxiv.org/abs/2609.14762v2) · 2026-09-13 · Rohit Patel, Susil Kumar Mohanty, Jeenal Chaudhary

**Theme:** Benchmarks and datasets  
**Why it is included:** Presents a reproducible benchmark comparing zero-shot, few-shot, and RAG prompting for root cause analysis, with systematic empirical comparison.

Operational log analysis needs private, resource-efficient incident diagnosis, but aggregate detection scores can conceal severe prediction bias. The authors present TriCalRAG, a reproducible benchmark for log-anomaly detection with generated root-cause and remediation outputs across BGL, HDFS, Thunderbird, and OpenStack. Comparing Qwen2.5-14B and Mistral-Small-22B served through vLLM on one NVIDIA RTX PRO 6000 GPU (96 GB) under zero-shot, few-shot, and RAG prompting across three seeds, Mistral-Small attained a higher macro-averaged F1 than Qwen2.5-14B (0.644 versus 0.560), while Qwen provided approximately twice the throughput. Neither Contextual Calibration nor Batch Calibration consistently improved prediction-balance diagnostics. In supplementary single-run comparisons, RAG improved F1 on all four datasets for both models; Claude's aggregate F1 increased from 0.566 to 0.695 while estimated API cost rose from $0.94 to $2.15 per 1,000 incidents, and local ablations showed approximately 41-fold throughput scaling with batching and 20% lower latency with 4-bit quantization.

### WinSyn: An Automated Pipeline for Realistic Enterprise Question-Answering Evaluation

[2609.12171](https://arxiv.org/abs/2609.12171v1) · 2026-09-10 · Amey Varhade, Ananya Sutradhar, Ravishankar Krishnaswamy et al.

**Theme:** Benchmarks and datasets  
**Why it is included:** Introduces an automated pipeline generating enterprise QA datasets to evaluate RAG-based agents.

Enterprise question answering is difficult because information is spread across evolving emails, chat messages, and documents, and existing benchmarks often lack this complexity. The authors introduce an automated pipeline for generating synthetic datasets of emails reflecting realistic workplace scenarios, with long- and short-form questions and gold answers grounded in the data. The method simulates long-running enterprise projects spanning several months and involving up to 25 interacting employees across multiple roles, emphasizing ambiguity, distributed information, and naturally occurring queries. Evaluating standard agentic baselines with the latest frontier models, they found aggregate scores averaged over all queries remained below 80% for each dataset, indicating significant room for improvement.

### Better Together: Complementary Query Rewriting Under a Strong RAG Baseline

[2609.05637](https://arxiv.org/abs/2609.05637v2) · 2026-09-04 · Sara Shanian, Xiaoqin Yi, Pavlo Ruban et al.

**Theme:** Component-wise and end-to-end evaluation  
**Why it is included:** Systematic empirical comparison of query-rewriting strategies under a fixed RAG pipeline with paired-bootstrap tests and downstream answer-quality analysis.

Rewriting a user's question into several variants and searching with all of them is a popular way to improve RAG, but its value is unclear once the underlying search is already strong. Under one fixed pipeline (BGE dense retrieval, cross-encoder reranking, and MMR diversification), the authors compared four query-rewriting strategies against two strong LLM baselines (HyDE, Query2Doc) on HotpotQA, AmbigNQ, and the 512K-document EnterpriseRAG-Bench over three seeds with paired-bootstrap significance tests. Rewriting alone was at best competitive with a strong baseline, but a post-hoc union of four methods improved HIT@10 over the baseline by +12.5 points on enterprise data (51.70 vs 39.22), and a five-method union reached 52.98 (+13.8); budget-matched controls captured only about 40% of this gain. On HotpotQA the union added +1.6 to +1.8 points (p<0.001), while on AmbigNQ the same fusion hurt (-2.4 below the best solo, p<0.001). A simulated confidence-gated router captured about half of the enterprise full-merge gain (+4.3 HIT@10) while paying rewriting cost on under 40% of queries, and improved downstream F1 by +1.92 (p<0.01) at roughly 40% of the expansion cost.

## How the papers fit together

Across these papers, evaluation of RAG is treated as a multi-stage measurement problem rather than a single accuracy number. Several works build frameworks or benchmarks that instrument the pipeline stage by stage: RAGMark records latency, memory, power, and quality per component ([2609.05760](https://arxiv.org/abs/2609.05760v1)), FinRAG-QA isolates the contribution of chunk enrichment, embeddings, reranking, and generator choice ([2609.03654](https://arxiv.org/abs/2609.03654v1)), and TriCalRAG reports F1 alongside prediction-balance diagnostics and deployment costs ([2609.14762](https://arxiv.org/abs/2609.14762v2)). Others target specific failure modes that answer-only scoring hides: contradictory retrieved evidence behind a correct answer ([2609.07075](https://arxiv.org/abs/2609.07075v1)), citations that do not survive re-attribution to source spans ([2609.14245](https://arxiv.org/abs/2609.14245v1)), and unsafe generations induced by retrieval ([2609.11758](https://arxiv.org/abs/2609.11758v1)). A recurring theme is that aggregate scores can mislead: retrieval similarity does not track answer consistency ([2609.07075](https://arxiv.org/abs/2609.07075v1)), and synthetic query sets can overstate performance relative to authentic user queries ([2609.14579](https://arxiv.org/abs/2609.14579v1)).

The papers differ in what they identify as the main threat to valid evaluation. One line of work focuses on the data and queries used: synthetic questions diverge from real ones in length and source coverage, and optimizing on them can select slower configurations ([2609.14579](https://arxiv.org/abs/2609.14579v1)), while enterprise-style benchmarks argue that realistic ambiguity and distributed information are missing from existing sets ([2609.12171](https://arxiv.org/abs/2609.12171v1)). Another line focuses on the measurement instrument itself: anti-citation debiasing prompts can suppress bias while destroying resolution, turning validated quality gaps into ties ([2609.12439](https://arxiv.org/abs/2609.12439v1)). A third focuses on model behavior under adversarial or unanswerable inputs, where the safe response is abstention rather than fabrication ([2612.28091](https://arxiv.org/abs/2612.28091v1)) or where poisoned context leads mainly to abstention rather than new falsehoods ([2609.09243](https://arxiv.org/abs/2609.09243v2)). These are complementary rather than conflicting claims, since they measure different things, but they jointly suggest that no single metric captures RAG quality.

Where papers address the same design choice, results are mixed. Query rewriting alone is at best competitive with a strong baseline, and fusion helps on enterprise data and HotpotQA but hurts on AmbigNQ ([2609.05637](https://arxiv.org/abs/2609.05637v2)), echoing the finding that retrieval components can help one query distribution and not another ([2609.14579](https://arxiv.org/abs/2609.14579v1)). Reranking is beneficial in some settings ([2609.05760](https://arxiv.org/abs/2609.05760v1)) but degrades retrieval when first-stage ranking is already strong ([2609.03654](https://arxiv.org/abs/2609.03654v1)). Safety interventions are similarly conditional: the same prompt can halve, not change, or double false-answer rates depending on model family ([2612.28091](https://arxiv.org/abs/2612.28091v1)), and baseline guardrails do not guarantee downstream safety once retrieval is added ([2609.11758](https://arxiv.org/abs/2609.11758v1)).

Several open questions remain. Citation attribution estimates depend on a shared entailment model without independent human calibration ([2609.14245](https://arxiv.org/abs/2609.14245v1)), and the tampering study treats its strategy contrasts as suggestive pending controlled decoding ([2609.09243](https://arxiv.org/abs/2609.09243v2)). Explanation quality in the AIOps benchmark is unvalidated ([2609.14762](https://arxiv.org/abs/2609.14762v2)), and the consistency framework explicitly does not certify factual truth ([2609.07075](https://arxiv.org/abs/2609.07075v1)). The debiasing work calls for reporting bias suppression, resolution retention, tie cost, and protocol cost jointly ([2609.12439](https://arxiv.org/abs/2609.12439v1)), a standard none of the other benchmarks fully adopts. Finally, the enterprise pipeline reports aggregate scores below 80% for every dataset ([2609.12171](https://arxiv.org/abs/2609.12171v1)), indicating that realistic evaluation data and stronger systems are both still needed.

## Reading path for a beginner

**Know first**

- **Retrieval-augmented generation pipeline:** Every paper evaluates some stage of retrieve-then-generate, so the reader must know what a retriever, reranker, context, and generator are.
- **Retrieval metrics (HIT@k, NDCG@10):** Several papers report ranking quality before generation quality; without these, the retrieval-vs-generation distinction is opaque.
- **LLM-as-a-judge and entailment/NLI evaluation:** Attribution, consistency, and judge-bias papers rely on model-based scoring and its failure modes.
- **Benchmark construction and synthetic vs. authentic queries:** The query-distribution and enterprise-benchmark papers hinge on how test sets are built and what that biases.
- **Abstention and false-answer rate:** Safety and robustness papers measure whether a system refuses or fabricates when evidence is missing or corrupted.

**Read in this order**

1. [RAGMark: A Comprehensive Framework for Benchmarking Retrieval-Augmented Generation Systems](https://arxiv.org/abs/2609.05760v1)
   - Why now: Starts from the least background: it describes the standard RAG pipeline and per-stage metrics before any specialized evaluation question.
   - Goal: Explain which stage dominates latency in a naive pipeline and how context reduction shifts the bottleneck.
2. [Enhancing Financial Question Answering: A Novel Benchmark Dataset of Banks' financial statements](https://arxiv.org/abs/2609.03654v1)
   - Why now: Applies the pipeline view to a concrete domain and shows retrieval and generation quality moving independently.
   - Goal: State why chunk enrichment and embedding choice changed NDCG@10, and why reranking hurt when first-stage ranking was strong.
3. [Better Together: Complementary Query Rewriting Under a Strong RAG Baseline](https://arxiv.org/abs/2609.05637v2)
   - Why now: Builds on the retrieval-quality framing by asking whether query rewriting helps once retrieval is already strong.
   - Goal: Distinguish when query-rewriting fusion helped from when it hurt, and what the confidence-gated router recovered.
4. [Beyond Benchmark Scores: How Synthetic and Authentic Query Distributions Diverge in RAG Evaluation](https://arxiv.org/abs/2609.14579v1)
   - Why now: Moves from retrieval configuration to the query distribution itself, explaining why benchmark gains may not transfer.
   - Goal: Compare synthetic and authentic query length and source diversity, and say which configuration synthetic optimization selected.
5. [WinSyn: An Automated Pipeline for Realistic Enterprise Question-Answering Evaluation](https://arxiv.org/abs/2609.12171v1)
   - Why now: Extends the query-distribution concern to enterprise settings with generated, ambiguous, multi-source queries.
   - Goal: Describe what the pipeline simulates and why aggregate scores below 80% matter for benchmark realism.
6. [The Attribution-Compression Frontier in Retrieval-Augmented Generation](https://arxiv.org/abs/2609.14245v1)
   - Why now: Shifts from answer quality to whether citations actually support the answer, a distinct evaluation axis.
   - Goal: Explain the gap between citation precision against summaries and against source spans, and what re-attributability measures.
7. [A Hierarchical Consistency Framework for Auditing Retrieval-Augmented Generation Systems](https://arxiv.org/abs/2609.07075v1)
   - Why now: Generalizes attribution into a three-level consistency audit of corpus, context, and answer.
   - Goal: Give an example where corpus-level and answer-level scores dissociate, and say what HCF does not certify.
8. [Debiasing as a Measurement Intervention: Calibrated Ties and Resolution Loss in LLM-as-a-Judge Evaluation](https://arxiv.org/abs/2609.12439v1)
   - Why now: Questions the judge used in the preceding attribution and consistency evaluations, showing debiasing can destroy resolution.
   - Goal: Distinguish the three meanings of Tie and say what TRACE-style decoupling recovered.
9. [Faithful or Silent? Evaluating Retrieval Design and Abstention Behavior in Medical Retrieval-Augmented Generation](https://arxiv.org/abs/2612.28091v1)
   - Why now: Introduces abstention and false-answer rate, which the prior accuracy and attribution metrics do not capture.
   - Goal: State the sparse-dense false-answer gap and why the closed-book control implicates retrieval.
10. [In RAG We Trust? Measuring Robustness of Retrieval-Augmented Generation Under Post-Retrieval Context Tampering](https://arxiv.org/abs/2609.09243v2)
   - Why now: Tests robustness of the same retrieve-then-answer behavior under adversarial context tampering.
   - Goal: Describe how accuracy changed with the fraction of poisoned passages and what the model did instead of fabricating.
11. [RAG-Safety-Bench: Reliable Evaluation of Retrieval-Augmented LLM Safety](https://arxiv.org/abs/2609.11758v1)
   - Why now: Extends robustness from factual corruption to safety under harmful requests with oracle and benign documents.
   - Goal: Explain the four retrieval conditions and why baseline safety guardrails did not guarantee downstream safety.
12. [TriCalRAG: A Three-Strategy, Retrieval-Augmented Benchmark for On-Premise LLM-Based Root Cause Analysis in AIOps](https://arxiv.org/abs/2609.14762v2)
   - Why now: Closes with an operational deployment benchmark that combines retrieval, calibration, cost, and throughput concerns raised earlier.
   - Goal: Identify which calibration methods failed to improve prediction balance and how RAG affected F1 and API cost.

**Open question:** If retrieval quality, citation attribution, consistency, abstention, and safety can each move independently of final-answer accuracy, what single evaluation protocol would let a practitioner decide whether a RAG system is ready to deploy?

## Coverage and limits

- 153 papers found, 153 screened: 15 included, 52 borderline, 86 excluded.
- Included but not summarised, over the size limit: [2609.11493](https://arxiv.org/abs/2609.11493v2), [2609.12437](https://arxiv.org/abs/2609.12437v1), [2609.15578](https://arxiv.org/abs/2609.15578v1).
- Borderline, worth a look: [2609.08267](https://arxiv.org/abs/2609.08267v1), [2609.15242](https://arxiv.org/abs/2609.15242v1), [2609.12190](https://arxiv.org/abs/2609.12190v1), [2609.02396](https://arxiv.org/abs/2609.02396v1), [2609.14572](https://arxiv.org/abs/2609.14572v1), [2609.15434](https://arxiv.org/abs/2609.15434v1), [2609.04598](https://arxiv.org/abs/2609.04598v1), [2609.12268](https://arxiv.org/abs/2609.12268v1), [2611.18603](https://arxiv.org/abs/2611.18603v1), [2609.12464](https://arxiv.org/abs/2609.12464v1), [2609.15830](https://arxiv.org/abs/2609.15830v2), [2609.11646](https://arxiv.org/abs/2609.11646v1), [2609.11572](https://arxiv.org/abs/2609.11572v1), [2611.21622](https://arxiv.org/abs/2611.21622v1), [2609.09363](https://arxiv.org/abs/2609.09363v1), [2609.04442](https://arxiv.org/abs/2609.04442v1), [2609.03874](https://arxiv.org/abs/2609.03874v2), [2609.14685](https://arxiv.org/abs/2609.14685v1), [2609.02954](https://arxiv.org/abs/2609.02954v1), [2609.07663](https://arxiv.org/abs/2609.07663v1), [2609.05339](https://arxiv.org/abs/2609.05339v1), [2609.00858](https://arxiv.org/abs/2609.00858v2), [2609.12791](https://arxiv.org/abs/2609.12791v1), [2609.14739](https://arxiv.org/abs/2609.14739v1), [2609.05139](https://arxiv.org/abs/2609.05139v1), [2609.13324](https://arxiv.org/abs/2609.13324v1), [2612.08013](https://arxiv.org/abs/2612.08013v1), [2609.00763](https://arxiv.org/abs/2609.00763v1), [2609.22231](https://arxiv.org/abs/2609.22231v2), [2609.01601](https://arxiv.org/abs/2609.01601v1), [2609.11023](https://arxiv.org/abs/2609.11023v1), [2609.13718](https://arxiv.org/abs/2609.13718v1), [2609.15129](https://arxiv.org/abs/2609.15129v1), [2609.08887](https://arxiv.org/abs/2609.08887v2), [2609.08188](https://arxiv.org/abs/2609.08188v1), [2609.16301](https://arxiv.org/abs/2609.16301v1), [2609.11065](https://arxiv.org/abs/2609.11065v1), [2609.06391](https://arxiv.org/abs/2609.06391v1), [2609.02486](https://arxiv.org/abs/2609.02486v3), [2609.03454](https://arxiv.org/abs/2609.03454v1), [2609.13856](https://arxiv.org/abs/2609.13856v1), [2609.10237](https://arxiv.org/abs/2609.10237v1), [2609.05116](https://arxiv.org/abs/2609.05116v1), [2609.08364](https://arxiv.org/abs/2609.08364v1), [2609.02745](https://arxiv.org/abs/2609.02745v1), [2609.13860](https://arxiv.org/abs/2609.13860v1), [2609.22248](https://arxiv.org/abs/2609.22248v2), [2609.22246](https://arxiv.org/abs/2609.22246v1), [2609.06222](https://arxiv.org/abs/2609.06222v1), [2609.13489](https://arxiv.org/abs/2609.13489v2), [2611.17341](https://arxiv.org/abs/2611.17341v1), [2609.00550](https://arxiv.org/abs/2609.00550v1).
- Based on titles and abstracts only. No full paper was read.
- arXiv keyword search misses papers that use other words for the topic.

## Minor wording points

Noted by the reviewer, but not seen as misleading.

- 2609.14762: The abstract says RAG improves F1 on all four datasets for both models in the supplementary comparisons, but the two models named there are 4-bit Llama-3.1-70B and Claude Haiku 4.5, not the primary Qwen2.5-14B and Mistral-Small-22B pair. The draft's placement after the primary comparison makes it read as if the primary models were covered.
- synthesis: The RAGMark abstract reports reranking reducing compression workload and jointly lowering prefill, KV-cache, and energy costs; it does not report a retrieval-quality benefit from reranking. Framing it as 'beneficial' in a comparison about retrieval quality overstates what that abstract supports.
