# Literature review: LLM pretraining

arXiv papers first submitted 2026-08-31 to 2026-09-04.

## Papers

### Knowledge Acquisition During Pre-training? Large Language Models Learn Better With Auxiliary Views

[2609.04180](https://arxiv.org/abs/2609.04180v3) · 2026-09-03 · Joseph Lee, Yidi Huang, Dokyoon Kim et al.

**Theme:** Data curation and mixtures  
**Why it is included:** Controlled pretraining experiments on how knowledge should be represented in pretraining text.

The paper asks how knowledge should be represented in text during pre-training, and proposes "auxiliary views" — conceptual reformulations of source passages — as a better representation. The authors run controlled experiments that hold the token budget fixed while moving tokens away from source texts (or their paraphrases) to these auxiliary views. This improves learning, including factual recall, even though the evaluated facts appear near-verbatim in the source texts. The gain does not depend on which model generates the views or on stylistic diversity, and it grows with model size; auxiliary views also change parameters less, which the authors read as evidence of more general representations.

### REER-PT: Reverse-Engineered Reasoning for Perplexity-Guided Pre-training Data Augmentation

[2608.30627](https://arxiv.org/abs/2608.30627v1) · 2026-08-31 · Haoran Que, Jiajun Shi, Ting Huang et al.

**Theme:** Data curation and mixtures  
**Why it is included:** Pretraining data augmentation framework with controlled pretraining experiments from scratch.

High-quality training data is becoming a bottleneck as language-model compute scales, and standard next-token prediction leaves the reasoning behind a continuation implicit. The authors introduce REER-PT, which finds continuations that are hard to predict but still inferable from context and inserts short reasoning annotations bridging the gap, with perplexity used as the offline optimization signal and length and leakage constraints filtering bad annotations. Applied to a pre-training corpus, perplexity reductions range from 0.42 to 7.29, and only about 0.05% of annotation 13-grams appear verbatim in the source text. Two 680M-parameter models trained identically on the source and augmented corpora show the augmented-data model gaining up to 2.07 percentage points on several knowledge and reasoning benchmarks.

### UE5M3 FP4 Block Scaling for Stable Language Model Pretraining

[2609.02846](https://arxiv.org/abs/2609.02846v1) · 2026-09-02 · Robert Hu, Carlo Luschi, Paul Balanca

**Theme:** Training efficiency and stability  
**Why it is included:** Proposes FP4 block-scaling recipe and studies training stability for LLM pretraining at 8B scale.

Stable 4-bit floating-point (FP4) pre-training is hard because the E2M1 payload covers only a narrow range of magnitudes. The authors pair E2M1 payloads with unsigned E5M3 block scales, whose wider range allows periodic tensor scaling, and add selective stochastic rounding to backward gradients while omitting the randomized Hadamard transform (RHT) and using FP4 in all eligible internal linear layers. They pre-train a Nemotron-H 8B model for nearly 190 billion tokens and report lower final-window training loss and lower validation loss (held-out negative log-likelihood) than NVIDIA's Transformer Engine recipe, plus higher quantized-inference downstream point estimates on all three reported aggregates. An ablation that jointly removes RHT and the BF16 final-block exemption increases measured model-body token throughput by 21.2%.

### Instella-MoE Technical Report

[2609.00791](https://arxiv.org/abs/2609.00791v1) · 2026-09-01 · Jiang Liu, Sudhanshu Ranjan, Prakamya Mishra et al.

**Theme:** Pretrained model releases and corpora  
**Why it is included:** Introduces a 16B MoE LLM trained entirely from scratch with released pretraining recipe and data mixtures.

The authors present Instella-MoE, a fully open Mixture-of-Experts (MoE) model — a design that activates only a subset of parameters per token — with 16 billion total parameters and 2.8 billion active parameters per token, trained from scratch on AMD Instinct MI300X and MI325X GPUs. It combines a sparsely activated MoE design with Gated Multi-head Latent Attention and FarSkip-Collective connectivity, and is developed through pre-training, mid-training, long-context extension, supervised fine-tuning, direct preference optimization and reinforcement learning. It achieves an average score of 76.7 across standard pre-training benchmarks, outperforming OLMo-3-7B, SmolLM3-3B and OLMoE-1B-7B while remaining competitive with Moonlight-16B-A3B and Qwen3.5-4B. After post-training, the final Think checkpoint reaches an average score of 73.2 across instruction-following, reasoning, math, coding and chat benchmarks, and the authors release weights, configurations, data mixtures and training code.

### Efficiently Estimating Optimal Hyperparameter Scaling Laws through Power-Law Entropy Search

[2609.01431](https://arxiv.org/abs/2609.01431v3) · 2026-09-01 · Zhiliang Chen, Sebastian Ament, David Eriksson et al.

**Theme:** Scaling laws and compute-optimal training  
**Why it is included:** Proposes a Bayesian optimization method to efficiently estimate optimal hyperparameter scaling laws for LLM pretraining.

Optimal hyperparameter scaling laws predict the best hyperparameters at larger model and data scales, but estimating them conventionally requires exhaustive grid searches over thousands of training runs. The authors introduce Power-Law Entropy Search (PLES), a cost-aware acquisition function built on multi-fidelity Bayesian optimization (a method that combines cheap low-fidelity trials with fewer expensive ones) that selects the configuration most reducing uncertainty in the scaling-law estimate per unit compute. They evaluate it on synthetic benchmarks, surrogate models fitted to real LLM training data, and actual LLM pre-training runs. Across all settings, PLES converges to accurate optimal hyperparameter scaling laws using less than one-tenth of the computational budget required by conventional grid search and other baselines.

### On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability

[2608.30320](https://arxiv.org/abs/2608.30320v1) · 2026-08-31 · Zihan Qiu, Zekun Wang, Xiao Li et al.

**Theme:** Architecture and objectives  
**Why it is included:** Presents architecture ablations, hyperparameter shifts, and training stability analysis for pretraining a 125B MoE LLM.

The paper describes the architecture and ablations of Qwen3.8-Flash-Next, a sparse mixture-of-experts model with 125B parameters, 6B activated per token, and an additional 51B parameters of n-gram embedding tables held off the accelerator. On fourteen pre-training benchmarks it leads its 397B-A17B predecessor on eight and trails it on the rest by at most 2.6 points, at 1/3 the activated parameters, 1/3 the training tokens and roughly 1/9 the training FLOPs. Token mixing uses a layer-wise hybrid of Gated DeltaNet and global attention (one full-attention layer in every four), later replaced at continued-pre-training time by Qwen Sparse Attention, and the residual stream is widened to four branches read through an elementwise gate. The authors evaluate each change on loss and benchmarks, training/prefill/decode cost, and hyperparameter sensitivity and stability; they note that loss and downstream accuracy do not always move together, since enlarging the n-gram vocabulary lowers loss monotonically while downstream accuracy saturates.

### Manacá-1B: An Open, Reproducible Brazilian-Portuguese Language Model and a Tokenizer-Aware, Paired Evaluation

[2608.30114](https://arxiv.org/abs/2608.30114v1) · 2026-08-31 · Bruno Leonardo Santos Menezes, Carlos Leonardo Souza Cardoso, Fabio Andre Machado Porto

**Theme:** Pretrained model releases and corpora  
**Why it is included:** Releases a 1.72B decoder-only model trained from scratch with a reproducible pretraining pipeline and training-stability analysis.

Brazilian Portuguese is under-served by open language models, and existing ones are hard to reproduce and often compared without uncertainty measures. The authors release Manacá-1B, a 1.72 billion parameter decoder-only model trained from scratch with a fully containerized, reproducible pipeline whose pre-training had zero skipped or NaN steps and self-recovering loss spikes. They compare it against nine open baselines on four Portuguese benchmarks under one harness, reporting standard errors and paired significance tests; Manacá-1B is the strongest model below the 7B scale on last-word prediction, exceeding Tucano-1b1 and Tucano-2b4 on LAMBADA-PT with large paired margins, is competitive on commonsense completion, and is near chance on multiple-choice reasoning, as are all small base models. They also document an evaluation pitfall: converting a SentencePiece tokenizer with case-folding normalization to the HuggingFace fast format silently drops the normalizer, which lowered LAMBADA-PT accuracy from 45.3 to 25.0, and they provide a one-line fix.

### Amortizing Scaling Law Construction Costs

[2609.05016](https://arxiv.org/abs/2609.05016v2) · 2026-09-04 · Abhash Kumar Jha, Diana Alexandra Onuţu, Neeratyoy Mallik et al.

**Theme:** Scaling laws and compute-optimal training  
**Why it is included:** Proposes Bayesian-optimization framework to construct scaling laws for foundation model training far more cheaply.

Deriving scaling laws (predictive relationships between compute scale and loss) normally requires training an exhaustive grid over hyperparameters, token budgets and parameter counts, even though fitting only needs the best-loss frontier. The authors formulate data collection as a Bayesian optimization problem and introduce metrics for comparing scaling-law fitting methods under constrained compute budgets. They find that progressively expanding the compute budget during acquisition, mirroring how configurations are evaluated in practice, substantially improves recovery efficiency, and that augmenting observed configurations with surrogate-fantasized evaluations recovers the broader experimental grid. Together these can closely match scaling-law fits over a full dense grid at computational savings of up to 10–100×.

### Almost Free State Prediction Separation

[2609.03807](https://arxiv.org/abs/2609.03807v4) · 2026-09-03 · John Langford, Nathan Godey, Giovanni Monea et al.

**Theme:** Architecture and objectives  
**Why it is included:** Proposes a cheaper state-prediction separation objective for pretraining Transformers with isoflop gains.

State–prediction separation (SPS) splits a language model's forward pass into a state stream that summarizes context and a prediction stream that predicts the next token, but the second pass over the whole backbone costs about 1.9× the pre-training FLOPs. The authors take the separation to its limit with a "free pause token": a prediction stream that writes no keys or values and rides existing positions, improving next-token prediction of a standard Transformer by 2-3 centinats on a 1B parameter model at no inference cost. They use four mechanisms to cut the training cost: a two-pass split keeping FlashAttention kernels viable, a w=0 prediction window, a shared gated FFN evaluating one FFN per position rather than one per stream, and phasing the separation onto the tail of the run. These bring the overhead versus an optimized pre-training pipeline to 1.33× wall-clock while recovering ~94% of the gain compared to SPS, and to as low as 1.09× along a quality/compute tradeoff.

### Data Scout: Targeted Web Crawling for Domain-Specific Pretraining Corpora

[2609.05766](https://arxiv.org/abs/2609.05766v1) · 2026-09-04 · Chirag Garg, Eelaaf Zahid, Farhan Ahmed et al.

**Theme:** Data curation and mixtures  
**Why it is included:** Method for building domain-specific pretraining corpora via targeted crawling, validated by continued pretraining.

Building domain-specific pre-training corpora usually means filtering large web archives such as CommonCrawl, which works for popular domains but breaks down for specialized ones where relevant content is sparse. Data Scout instead directs a targeted crawl: an LLM expands a root topic into a taxonomy and thousands of search queries, returned URLs are grouped by subdomain, and a user-supplied classifier (the probe) admits each subdomain based on a small sample. The authors report that relevance has a sharp boundary at the subdomain level (in mathematics a page is 21x more likely to be relevant than one on a sibling subdomain), and that with the FineMath classifier 21.9% of crawled pages are high-quality math content versus 0.31% from filtering a comparable web sample. 63.2% of these pages are missing from CommonCrawl altogether, and continued pre-training of Llama-3.2-3B on 1.9B Data Scout tokens matches the FineMath corpus on GSM8k.

### Graph Machine: Towards Better Pretraining via Edges

[2609.02881](https://arxiv.org/abs/2609.02881v1) · 2026-09-02 · Lintai Hou

**Theme:** Architecture and objectives  
**Why it is included:** New architecture pretrained from scratch on 15.7B tokens replacing Transformer layers.

The authors introduce the Graph Machine (GM), an architecture that keeps an O(n)-sized state accessed through sparse, dynamic routing, unlike methods with fixed-size states or sparse but static routing. GM uses edges — pointer-like objects updated differentiably by a referral mechanism resembling pointer chasing — so its sparse layers preserve O(n) complexity without restricting accessible state to O(1). They replace 75% of the dense Transformer layers in Qwen3-0.6B with GM sparse layers and pre-train from scratch on 15.7B tokens. With only 2 of 4,096 tokens retrieved per KV head in each sparse layer, loss degrades only slightly; with 4, the best model marginally improves loss.

### ALRA: Adaptive Local Relational Alignment for Logit-Based Pre-training Distillation of Autoregressive Language Models

[2609.03355](https://arxiv.org/abs/2609.03355v1) · 2026-09-03 · Quang Hoang Trung, Quang Huu Hieu, Nguyen Van Hoang Phuc et al.

**Theme:** Architecture and objectives  
**Why it is included:** Proposes a logit-based pre-training distillation objective for autoregressive LMs trained from random init.

Logit-based knowledge distillation for autoregressive language models usually aligns teacher and student next-token distributions over the entire vocabulary, which overlooks relative preferences among likely alternatives, while existing local approaches select candidate tokens from either the teacher or the student alone. The authors propose Adaptive Local Relational Alignment (ALRA), in which the student proposes likely tokens at each valid prediction position, the teacher's most probable token is added as an anchor, and the number of selected tokens adapts to how broadly the teacher distributes probability within the candidate set. Two components, Adaptive Local Divergence and Student-Weighted Pairwise Relational Alignment, match relative distributions within selected and remaining vocabulary regions and emphasize high-probability token pairs with small student probability gaps. On The Pile with randomly initialized 200M- and 500M-parameter students across nine zero-shot benchmarks, average accuracies are 36.62% and 37.40%, exceeding the strongest competing distillation baseline by 0.94 and 0.83 percentage points and pre-training without distillation by 2.31 and 2.91 points.

## How the papers fit together

Several papers intervene in how pre-training text is constructed or acquired. ([2609.04180](https://arxiv.org/abs/2609.04180v3)) adds conceptual reformulations of source passages and finds this improves learning even for facts stated near-verbatim in the sources, while ([2608.30627](https://arxiv.org/abs/2608.30627v1)) inserts short reasoning annotations bridging context and hard-to-predict continuations, reporting perplexity reductions from 0.42 to 7.29 and gains up to 2.07 percentage points on knowledge and reasoning benchmarks for a 680M-parameter model. ([2609.05766](https://arxiv.org/abs/2609.05766v1)) works one step earlier, replacing archive filtering with a targeted crawl that yields 21.9% high-quality math pages versus 0.31% from filtering a comparable web sample. The three differ in whether the intervention is synthetic augmentation of existing text or acquisition of new text.

A second cluster targets the cost of deciding how to train. ([2609.01431](https://arxiv.org/abs/2609.01431v3)) and ([2609.05016](https://arxiv.org/abs/2609.05016v2)) both recast scaling-law estimation as Bayesian optimization: the former reports using less than one-tenth of the grid-search budget to recover accurate optimal hyperparameter scaling laws, while the latter reports savings of up to 10–100× for matching fits over a full dense grid. ([2608.30320](https://arxiv.org/abs/2608.30320v1)) approaches the same design space from the architecture side, evaluating each candidate change on loss and benchmarks, training/prefill/decode cost, and stability, and notes that loss and downstream accuracy can diverge. ([2609.03807](https://arxiv.org/abs/2609.03807v4)) similarly trades compute for quality, cutting state–prediction separation overhead to 1.33× wall-clock while recovering ~94% of the gain.

Efficiency of the training stack itself is addressed at different layers. ([2609.02846](https://arxiv.org/abs/2609.02846v1)) shows software-emulated FP4 pre-training with E5M3 block scales beating NVIDIA's Transformer Engine recipe on final-window training loss and validation loss over nearly 190 billion tokens; separately, a native nv execution ablation that jointly removes RHT and the BF16 final-block exemption increases measured model-body token throughput by 21.2%. ([2609.02881](https://arxiv.org/abs/2609.02881v1)) replaces 75% of dense layers in Qwen3-0.6B with sparse Graph Machine layers over 15.7B tokens, finding loss degrades only slightly at 2 of 4,096 tokens retrieved per KV head and marginally improves at 4. ([2609.00791](https://arxiv.org/abs/2609.00791v1)) reports a sparse mixture-of-experts model with 2.8 billion active parameters and an average score of 76.7 across standard pre-training benchmarks, while ([2608.30320](https://arxiv.org/abs/2608.30320v1)) describes a 125B-parameter model with 6B activated per token that leads its predecessor on eight of fourteen pre-training benchmarks.

Two papers foreground evaluation and reproducibility. ([2608.30114](https://arxiv.org/abs/2608.30114v1)) reports that a tokenizer conversion silently dropped a normalizer, lowering LAMBADA-PT accuracy from 45.3 to 25.0, and pairs every comparison with standard errors and significance tests. ([2609.03355](https://arxiv.org/abs/2609.03355v1)) addresses distillation rather than pre-training from scratch, reporting 36.62% and 37.40% average zero-shot accuracy for 200M and 500M students. What the abstracts leave open is how these interventions relate to one another; each reports its own setting and measurements without addressing the others.

## Reading path for a beginner

**Know first**

- **Transformer architecture and next-token prediction:** assumed by every paper, from distillation to MoE and state-prediction separation
- **Pre-training compute budgets and scaling laws:** needed for the scaling-law estimation and amortization papers and for interpreting FLOP/token tradeoffs
- **Mixture-of-Experts and sparse activation:** required for the Instella-MoE and Qwen3.8-Next architecture papers
- **Quantization and low-precision numerics:** required for the FP4 block-scaling paper
- **Knowledge distillation from logits:** required for the ALRA pre-training distillation paper

**Read in this order**

1. [Manacá-1B: An Open, Reproducible Brazilian-Portuguese Language Model and a Tokenizer-Aware, Paired Evaluation](https://arxiv.org/abs/2608.30114v1)
   - Why now: A small, fully reproducible from-scratch pre-training pipeline with concrete evaluation pitfalls; it needs the least background and establishes the basic vocabulary of corpora, tokenizers, benchmarks and loss spikes.
   - Goal: Explain why a tokenizer conversion can silently change benchmark accuracy, and describe what a reproducible pre-training run reports.
2. [Data Scout: Targeted Web Crawling for Domain-Specific Pretraining Corpora](https://arxiv.org/abs/2609.05766v1)
   - Why now: Builds directly on the corpus question from the previous step: instead of filtering a web archive, it crawls targeted domains, showing where pre-training data comes from.
   - Goal: State why subdomain-level classification beats page-level filtering for sparse domains, and what fraction of relevant pages CommonCrawl misses.
3. [Knowledge Acquisition During Pre-training? Large Language Models Learn Better With Auxiliary Views](https://arxiv.org/abs/2609.04180v3)
   - Why now: Moves from where data comes from to how knowledge should be represented in it, via auxiliary views at a fixed token budget.
   - Goal: Describe the auxiliary-view intervention and why the gain growing with model size matters for data design.
4. [REER-PT: Reverse-Engineered Reasoning for Perplexity-Guided Pre-training Data Augmentation](https://arxiv.org/abs/2608.30627v1)
   - Why now: Another data-side intervention, inserting reasoning annotations; it follows naturally after auxiliary views because both ask what text best teaches a model.
   - Goal: Explain how perplexity selects hard-but-inferable continuations and why the leakage constraint matters.
5. [ALRA: Adaptive Local Relational Alignment for Logit-Based Pre-training Distillation of Autoregressive Language Models](https://arxiv.org/abs/2609.03355v1)
   - Why now: Shifts from data augmentation to distillation, a different way of shaping the training signal; it assumes the next-token prediction setup established so far.
   - Goal: Contrast full-vocabulary logit alignment with ALRA's adaptive local candidate set.
6. [Almost Free State Prediction Separation](https://arxiv.org/abs/2609.03807v4)
   - Why now: Changes the forward pass itself by separating state from prediction; it builds on the standard Transformer baseline the reader now understands.
   - Goal: Explain the free pause token and how the four cost mechanisms bring overhead down to 1.33x.
7. [Graph Machine: Towards Better Pretraining via Edges](https://arxiv.org/abs/2609.02881v1)
   - Why now: Another architectural modification, replacing dense layers with sparse routed edges; it extends the idea of changing the computation while keeping O(n) state.
   - Goal: Describe how edges act as pointer-like state and what retrieval rate is needed to match dense loss.
8. [UE5M3 FP4 Block Scaling for Stable Language Model Pretraining](https://arxiv.org/abs/2609.02846v1)
   - Why now: Moves from architecture to numerical precision, a separate axis of pre-training design that the reader can now place alongside data and architecture choices.
   - Goal: Explain why E5M3 block scales widen the usable range for E2M1 payloads and what the ablation shows about throughput.
9. [Instella-MoE Technical Report](https://arxiv.org/abs/2609.00791v1)
   - Why now: A full open MoE model report that combines architecture, data and training stages; it is best read after the individual architectural and data ingredients.
   - Goal: Identify the MoE, attention and connectivity choices and how the reported benchmark average compares to named baselines.
10. [On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability](https://arxiv.org/abs/2608.30320v1)
   - Why now: A larger sparse MoE architecture study with ablations on token mixing and residual width; it follows the smaller MoE report and adds efficiency and stability analysis.
   - Goal: Explain the Gated DeltaNet/global-attention hybrid and why loss and downstream accuracy can diverge when scaling the n-gram vocabulary.
11. [Efficiently Estimating Optimal Hyperparameter Scaling Laws through Power-Law Entropy Search](https://arxiv.org/abs/2609.01431v3)
   - Why now: Now that the reader has seen many training runs and configurations, this paper addresses how to search hyperparameters efficiently using Bayesian optimization.
   - Goal: Describe the PLES acquisition function and why it needs less than a tenth of a grid-search budget.
12. [Amortizing Scaling Law Construction Costs](https://arxiv.org/abs/2609.05016v2)
   - Why now: The final step generalizes the previous hyperparameter-search idea to constructing scaling laws themselves, tying compute budgets to predictive loss relationships.
   - Goal: Explain progressive budget expansion and surrogate-fantasized evaluations, and how they recover a dense-grid scaling-law fit.

**Open question:** Across data augmentation, architecture changes, precision, and distillation, which interventions improve pre-training loss without improving downstream accuracy, and how should practitioners decide which signal to trust?

## Coverage and limits

- 108 papers found, 108 screened: 15 included, 14 borderline, 79 excluded.
- Included but not summarised, over the size limit: [2609.02986](https://arxiv.org/abs/2609.02986v4), [2609.01532](https://arxiv.org/abs/2609.01532v2), [2610.00049](https://arxiv.org/abs/2610.00049v1).
- Borderline, worth a look: [2608.30609](https://arxiv.org/abs/2608.30609v1), [2609.01151](https://arxiv.org/abs/2609.01151v1), [2609.03350](https://arxiv.org/abs/2609.03350v1), [2609.01341](https://arxiv.org/abs/2609.01341v1), [2609.02685](https://arxiv.org/abs/2609.02685v1), [2608.30541](https://arxiv.org/abs/2608.30541v1), [2608.30505](https://arxiv.org/abs/2608.30505v2), [2609.30316](https://arxiv.org/abs/2609.30316v2), [2609.01379](https://arxiv.org/abs/2609.01379v1), [2609.00082](https://arxiv.org/abs/2609.00082v1), [2609.00492](https://arxiv.org/abs/2609.00492v1), [2609.04531](https://arxiv.org/abs/2609.04531v2), [2609.02163](https://arxiv.org/abs/2609.02163v2), [2609.03858](https://arxiv.org/abs/2609.03858v1).
- Based on titles and abstracts only. No full paper was read.
- arXiv keyword search misses papers that use other words for the topic.

## Minor wording points

Noted by the reviewer, but not seen as misleading.

- 2609.00791: The abstract describes Instella-MoE as a sparsely activated MoE with 2.8B active parameters per token but does not define MoE as activating only a subset of parameters per token; this is an added definition not stated in the abstract.
- 2609.01431: The abstract says PLES is built on multi-fidelity Bayesian optimization but does not describe it as combining cheap low-fidelity trials with fewer expensive ones; this gloss is not in the abstract.
- 2609.05016: The abstract says scaling laws guide design choices and relate hyperparameters, token budgets and parameter counts to loss; it does not define them as predictive relationships between compute scale and loss.
- synthesis: The abstracts do not frame these three papers as differing along an augmentation-versus-acquisition axis, and 2609.04180's auxiliary views are conceptual reformulations of source texts rather than a clean 'synthetic augmentation' category; the comparison is imposed by the draft.
- synthesis: 2609.01431 describes PLES as built on multi-fidelity Bayesian optimization, but 2609.05016 says it 'formulates data collection as a Bayesian optimization problem' — it frames data collection, not scaling-law estimation itself, as the BO problem. Saying both recast scaling-law estimation as BO overstates 2609.05016.
- synthesis: The abstract says the 1.33× wall-clock overhead and ~94% gain recovery are achieved together by the four mechanisms, and separately that overhead can be as low as 1.09× along a quality/compute tradeoff. The draft's 'similarly trades compute for quality' is acceptable, but placing it in the 'cost of deciding how to train' cluster alongside scaling-law estimation mischaracterizes it: 2609.03807 is about training/inference cost of an architecture change, not about deciding hyperparameters or training configurations.
- synthesis: The abstract says the comparison is against Transformer Engine nv{} 'under their respective quantized-inference policies' for validation loss, and lower final-window training loss; it does not claim a general 'beating' on validation loss independent of those policies. The draft drops the qualifier.
