# Literature review: sign language translation

arXiv papers first submitted 2026-09-01 to 2026-09-30.

## Papers

### SignGPT: Toward LLM-Mediated Sign Language Interaction through Gloss-Free Translation and Generation

[2609.21709](https://arxiv.org/abs/2609.21709v1) · 2026-09-18 · Ronghui Li, Jun Dong, Zhongyuan Hu et al.

**Theme:** Gloss-based and gloss-free pipelines  
**Why it is included:** Unified gloss-free framework for sign language translation and generation with benchmark evaluation.

Large language models (LLMs) offer limited support for sign language interaction, and translation (sign to text) and generation (text to sign) are usually handled by separate models. The authors present SignGPT, a unified pose-based framework for gloss-free sign language translation (SLT) and sign language generation (SLG); 'gloss-free' means it works without intermediate word-level sign labels, and 'pose-based' means it uses body, hand and facial motion keypoints rather than raw video. SignGPT combines part-aware hierarchical motion representations inside a shared language model and uses asymmetric multi-token prediction and progressive training for bidirectional modelling. It is evaluated on How2Sign (American Sign Language) and Phoenix-2014T (German Sign Language) through benchmark comparisons, qualitative analyses and component ablations, and an exploratory study with 12 Deaf ASL signers assesses an LLM-mediated sign-to-sign response pipeline, which the authors say highlights the potential of unified modelling for sign language conversation.

### Beyond BLEU: A Case for Redefining Sign Language Translation Benchmarks

[2609.03734](https://arxiv.org/abs/2609.03734v2) · 2026-09-03 · Oline Ranum, Edward Fish, Simon Hadfield et al.

**Theme:** Sign language translation datasets and benchmarks  
**Why it is included:** Centrally analyzes and redefines evaluation benchmarks for sign language translation.

BLEU-4 is the standard metric for evaluating sign language translation (SLT), but the authors argue that spoken-language metrics may not reflect sign language proficiency, and that in this multimodal, low-resource setting models can exploit spurious correlations and spoken-language priors instead of learning stronger sign representations. They examine the relationship between spatio-temporal understanding and BLEU-4 across six SLT models on Phoenix-2014T and CSL-Daily, finding that gains in BLEU-4 are not on their own evidence of better sign language understanding. They introduce an alternative inspired by language-learning assessment: an open-weight-LLM question-answering protocol that measures preservation of salient content. This protocol aligns more closely with human rankings and is six to seven times more paraphrase-invariant than BLEU-4, and it is more robust to train-test overlap. Applied to SLT, it gives a different picture: the five gloss-free systems are largely within noise of one another on Phoenix-2014T, while the gloss-supervised system stands 9.3 points higher, a gap invisible to BLEU-4.

### SignFLIP: A Unified Model for Sign Language Translation and Generation via Stage-wise Alignment at Scale

[2609.35225](https://arxiv.org/abs/2609.35225v1) · 2026-09-28 · Zhaoyi An, Sihan Tan, Youngbae Hwang et al.

**Theme:** Sign-to-text translation models  
**Why it is included:** Unified LLM framework for sign language translation and generation evaluated on multiple benchmarks.

Sign language translation and generation both aim at bidirectional alignment between text and sign representations, but existing approaches either treat them as isolated tasks or verify them only on limited datasets. The authors propose SignFLIP, a unified LLM-centred framework for translation and generation that uses a symmetric architecture and a stage-wise training strategy built on large-scale data. The shared sign-text representation is progressively refined: pre-alignment facilitates subsequent sign language translation (SLT), and the SLT-adapted representation further benefits sign language generation (SLG). Experiments on multiple benchmarks show competitive performance compared with task-specific models on both translation and generation, as well as strong transferability to sign language recognition.

### Investigating Temporal Motion Features for Pose-to-Text Indian Sign Language Translation

[2609.12993](https://arxiv.org/abs/2609.12993v1) · 2026-09-11 · Manav Dhamecha, Praveen Kumar Chandaliya, Pruthwik Mishra

**Theme:** Sign-to-text translation models  
**Why it is included:** Pose-to-text Indian Sign Language translation system with motion features evaluated on a shared task.

This work studies pose-to-text Indian Sign Language Translation for the WSLP 2026 Shared Task, asking how the scale of a pretrained T5 model and explicit motion features affect results. Pose sequences are projected into the T5 embedding space through a lightweight pose encoder, and the whole model is fine-tuned to generate English text; the data consist of a test set with 5,334 examples and a validation set with 5,257 examples. Comparing T5-small, T5-base and T5-large, T5-small achieves the best BLEU and ROUGE scores among the spatial-only models, while T5-large obtains the highest chrF score. Adding explicit frame-to-frame pose differences (T5-small + Motion) yields the largest single improvement in the study, substantially improving BLEU over the spatial-only baseline and making it the strongest model overall on that metric. The submitted system ranked 5th on the official WSLP 2026 SLT testing leaderboard.

### Rethinking Sign Language Translation: The Impact of Signer Dependence on Model Evaluation

[2609.07965](https://arxiv.org/abs/2609.07965v1) · 2026-09-07 · Keren Artiaga, Sabyasachi Kamila, Haithem Afli et al.

**Theme:** Sign language translation datasets and benchmarks  
**Why it is included:** Central analysis of signer-dependent evaluation protocols for sign language translation models.

Sign language translation evaluations are largely signer-dependent, with the same signers appearing in training, development and test sets, which raises the question of whether models generalise or rely on signer-specific regularities. The authors run signer-fold cross-validation on three leading publicly available gloss-free SLT models (GFSLT-VLP, GASLT and SignCL) on CSL-Daily and PHOENIX14T. Under signer-independent evaluation performance drops sharply: on PHOENIX14T, GFSLT-VLP falls from BLEU-4 21.44 to 3.59 and ROUGE-L 42.49 to 11.89, GASLT from 15.74 to 8.26, and SignCL from 22.74 to 3.66. They also observe that in CSL-Daily many target sentences are performed by multiple signers, so common splits can place identical sentences in both training and test, inflating absolute scores by rewarding recall of recurring sentences. They recommend signer-independent protocols, sentence-disjoint splits, and reporting both evaluation types together with train-test sentence overlap.

### DiscoSign: Discourse-Aware Text to Sign Language Gloss Translation

[2609.02796](https://arxiv.org/abs/2609.02796v1) · 2026-09-02 · Vasileios Baltatzis, Mert Inan, Connor Gillis et al.

**Theme:** Gloss-based and gloss-free pipelines  
**Why it is included:** Introduces a discourse-aware LLM framework for text-to-sign gloss translation with new evaluation metrics.

Sign language processing systems have traditionally worked at the sentence level, ignoring discourse phenomena that the authors say are fundamental to sign language comprehension. DiscoSign is a computational approach for discourse-aware text-to-sign-language gloss translation (producing glosses, i.e. word-level sign labels) grounded in linguistic research, built as a modular LLM-based translation framework. It addresses three phenomena: spatial coreference resolution, where entities keep consistent spatial locations throughout discourse; Question-Answer Clauses, pseudocleft structures serving specific discourse functions; and concept-gloss consistency, ensuring stable mappings between English concepts and American Sign Language signs. Because traditional translation metrics fail to capture discourse-level quality, the authors introduce new metrics for each dimension of discourse coherence. Experiments on sentence-level and discourse-level datasets show significantly improved spatial consistency and entity tracking relative to sentence-only translation, while single-sentence gloss translation quality remains competitive.

### Simultaneous Translation between Sign Languages

[2609.35608](https://arxiv.org/abs/2609.35608v1) · 2026-09-28 · Zetian Wu, Bowen Xie, Stefan Lee et al.

**Theme:** Multimodal and multilingual sign translation  
**Why it is included:** Presents the first simultaneous sign-to-sign translation system with streaming latency metrics.

Deaf and hard-of-hearing signers cannot converse in real time across different sign languages, because existing sign-to-sign translation systems run offline and need the full source clip before emitting any target sign. The authors present what they describe as the first simultaneous sign-to-sign (S2S) translation system, with two wait-k regimes: test-time wait-k inference applied directly to a full-sentence model, and a trained wait-k model using stochastic multi-path supervision (wait-k means the system waits for a fixed number of source signs before producing output). They also introduce ca-Stream-AL, a computation-aware latency metric for streaming output. Averaged across six S2S directions on a smaller human-verified test set and a larger synthetic S2S corpus, the streaming system achieves a 38% ca-Stream-AL reduction while staying within a 9% DTW-PA-MPJPE increase and a 2.1 BLEU-4 drop compared with the full-sentence baseline. A word-order case study probes how the streaming model handles word-order mismatch between sign languages.

## How the papers fit together

Several papers converge on unifying sign language translation (sign to text) and generation (text to sign) inside a single large language model rather than treating them as separate tasks. SignGPT ([2609.21709](https://arxiv.org/abs/2609.21709v1)) builds a pose-based, gloss-free framework with a shared language model and reports benchmark and ablation results plus an exploratory study with 12 Deaf ASL signers. SignFLIP ([2609.35225](https://arxiv.org/abs/2609.35225v1)) pursues the same bidirectional goal with a symmetric architecture and stage-wise training at scale, reporting competitive performance against task-specific models and transfer to sign language recognition. Both abstracts describe their systems as unified and bidirectional, but they use different architectures and training schemes, and neither abstract reports a head-to-head comparison, so it is not possible to say which approach is stronger.

A second thread questions how these systems are evaluated. One paper ([2609.03734](https://arxiv.org/abs/2609.03734v2)) argues that BLEU-4 gains are not on their own evidence of better sign language understanding, and proposes an LLM question-answering protocol measuring content preservation; with it, five gloss-free systems are largely within noise on Phoenix-2014T while a gloss-supervised system stands 9.3 points higher. Another ([2609.07965](https://arxiv.org/abs/2609.07965v1)) shows that signer-dependent splits can substantially overestimate SLT capability: under signer-independent evaluation, BLEU-4 for GFSLT-VLP on PHOENIX14T falls from 21.44 to 3.59, and similar sharp drops occur for GASLT and SignCL; it recommends signer-independent protocols, sentence-disjoint splits, and reporting both evaluation types with train-test overlap. These two papers differ in method (a new metric versus re-splitting the data) and in what they claim, but both suggest that standard benchmark numbers need to be read with care. Because they measure different things, their findings are complementary rather than directly comparable.

Other work targets settings that sentence-level pipelines handle poorly. DiscoSign ([2609.02796](https://arxiv.org/abs/2609.02796v1)) moves beyond single sentences to discourse-level text-to-gloss translation, addressing spatial coreference, Question-Answer Clauses and concept-gloss consistency, and introduces discourse-level metrics because standard ones miss such quality. Simultaneous sign-to-sign translation ([2609.35608](https://arxiv.org/abs/2609.35608v1)) addresses real-time conversation across sign languages, reporting a 38% ca-Stream-AL reduction with a 2.1 BLEU-4 drop relative to a full-sentence baseline. A study on Indian Sign Language ([2609.12993](https://arxiv.org/abs/2609.12993v1)) finds that adding explicit frame-to-frame motion features to T5-small gave the largest single improvement in that study, ahead of simply scaling the T5 model. These papers use different datasets and metrics, so their gains cannot be ranked against each other.

Across the set, the shared concerns are data scale, evaluation validity and the gap between benchmark scores and real use. What remains open is how unified translation-generation models ([2609.21709](https://arxiv.org/abs/2609.21709v1), [2609.35225](https://arxiv.org/abs/2609.35225v1)) would fare under the signer-independent protocols and content-based metrics proposed elsewhere ([2609.07965](https://arxiv.org/abs/2609.07965v1), [2609.03734](https://arxiv.org/abs/2609.03734v2)), and whether discourse-level ([2609.02796](https://arxiv.org/abs/2609.02796v1)) and streaming ([2609.35608](https://arxiv.org/abs/2609.35608v1)) requirements can be met without the quality losses those abstracts report.

## Reading path for a beginner

**Know first**

- **Sign language glosses:** Several papers contrast gloss-free and gloss-supervised systems, and DiscoSign outputs glosses, so the reader must know what a gloss is.
- **BLEU and ROUGE metrics:** Papers report BLEU-4, chrF and ROUGE, and one paper critiques BLEU, so metric literacy is needed to interpret results.
- **Pose keypoint representations:** SignGPT and the Indian Sign Language paper use body, hand and facial keypoints instead of raw video.
- **Encoder-decoder and LLM fine-tuning basics:** Most systems project sign features into a pretrained language model (T5 or an LLM) and fine-tune it.
- **Train/test splits and signer dependence:** One paper shows evaluation scores collapse under signer-independent splits, which changes how all other results should be read.

**Read in this order**

1. [Investigating Temporal Motion Features for Pose-to-Text Indian Sign Language Translation](https://arxiv.org/abs/2609.12993v1)
   - Why now: Simplest entry point: a single pose encoder into T5, one language, one shared task, with clear ablations on model size and motion features.
   - Goal: Explain why adding frame-to-frame pose differences helped more than scaling T5, and what BLEU and chrF each measure.
2. [DiscoSign: Discourse-Aware Text to Sign Language Gloss Translation](https://arxiv.org/abs/2609.02796v1)
   - Why now: Moves from sentence-level to discourse-level translation and introduces glosses explicitly, building on the sentence-level pipeline just read.
   - Goal: State the three discourse phenomena DiscoSign handles and why sentence-level metrics miss them.
3. [Rethinking Sign Language Translation: The Impact of Signer Dependence on Model Evaluation](https://arxiv.org/abs/2609.07965v1)
   - Why now: Now that the reader has seen standard BLEU-style evaluation, this paper shows those numbers may be inflated by signer and sentence overlap.
   - Goal: Describe the signer-fold protocol and explain the BLEU-4 drop on PHOENIX14T for GFSLT-VLP.
4. [Beyond BLEU: A Case for Redefining Sign Language Translation Benchmarks](https://arxiv.org/abs/2609.03734v2)
   - Why now: Extends the evaluation critique from splits to the metric itself, proposing an LLM question-answering alternative to BLEU-4.
   - Goal: Summarise the evidence that BLEU-4 gains do not imply better sign understanding, and how the proposed protocol differs.
5. [SignFLIP: A Unified Model for Sign Language Translation and Generation via Stage-wise Alignment at Scale](https://arxiv.org/abs/2609.35225v1)
   - Why now: With evaluation caveats in hand, this paper presents a unified translation-plus-generation framework and stage-wise alignment at scale.
   - Goal: Explain how pre-alignment and SLT adaptation are claimed to help generation, and check the claims against the earlier evaluation concerns.
6. [SignGPT: Toward LLM-Mediated Sign Language Interaction through Gloss-Free Translation and Generation](https://arxiv.org/abs/2609.21709v1)
   - Why now: Another unified LLM framework, but gloss-free and pose-based, adding asymmetric multi-token prediction and a Deaf-signer user study.
   - Goal: Compare SignGPT's pose-based, gloss-free design with SignFLIP's approach and say what the 12-signer study does and does not establish.
7. [Simultaneous Translation between Sign Languages](https://arxiv.org/abs/2609.35608v1)
   - Why now: Closes the loop by moving from offline full-sentence translation to streaming sign-to-sign translation, which depends on the translation and generation ideas above.
   - Goal: Define wait-k and ca-Stream-AL, and explain the latency-versus-quality trade-off the system reports.

**Open question:** If signer-independent splits and content-preservation metrics change the ranking of systems so much, which of these translation and generation architectures actually generalises to new signers, and how would that be measured consistently across papers?

## Coverage and limits

- 23 papers found, 23 screened: 7 included, 6 borderline, 10 excluded.
- Borderline, worth a look: [2609.08496](https://arxiv.org/abs/2609.08496v1), [2609.32250](https://arxiv.org/abs/2609.32250v1), [2609.39869](https://arxiv.org/abs/2609.39869v1), [2609.14122](https://arxiv.org/abs/2609.14122v2), [2609.05742](https://arxiv.org/abs/2609.05742v2), [2609.33090](https://arxiv.org/abs/2609.33090v1).
- Based on titles and abstracts only. No full paper was read.
- arXiv keyword search misses papers that use other words for the topic.

## Minor wording points

Noted by the reviewer, but not seen as misleading.

- 2609.21709: The abstract says the framework is pose-based and gloss-free and mentions body, hand and facial motion, but it does not define gloss-free as working without word-level labels or state that pose replaces raw video.
- 2609.02796: The abstract describes text to sign language gloss translation but does not define glosses as word-level sign labels; this definition is added from outside the abstract.
- 2609.35608: The abstract names two wait-k regimes but does not explain what wait-k means; the explanation is not in the abstract.
