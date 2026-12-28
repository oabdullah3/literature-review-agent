# Literature review: large language models in classroom education

arXiv papers first submitted 2026-09-01 to 2026-09-14.

## Papers

### Beyond Problem Solving: Large Language Models for Emotional and Reflective Support in Mathematics Learning

[2609.02611](https://arxiv.org/abs/2609.02611v1) · 2026-09-02 · Vera Rief, Mirella Hladký, Minju Yoo et al.

**Theme:** LLM tutoring and feedback  
**Why it is included:** Classroom study with 7th graders of an LLM-powered tutoring system providing emotional and cognitive support in math.

Intelligent Tutoring Systems (ITSs) — adaptive computer tutors — usually target cognitive support and rarely address students' emotional states. The authors built "Math with Matt", an algebra ITS that uses large language models (LLMs) to add a mindful chat with a pedagogical agent (an on-screen tutor character) plus mindful feedback and hint messages, and compared it with a cognitive-support-only version in a classroom study with 7th graders. Overall, the ITS reduced executive state-math anxiety (anxiety experienced while working on the task) and improved math learning, but no significant differences emerged between the two conditions. Students with the mindfulness interventions showed higher learning efficiency and well-balanced problem-solving, reaching similar learning with less time and fewer requested hints, and they rated the agent as more supportive and caring.

### Socrates went Nuclear: Comparing Interaction Strategies for AI systems in a Learning Context using Brain Sensing

[2609.00584](https://arxiv.org/abs/2609.00584v1) · 2026-09-01 · Alexandre Clin Deffarges, Nataliya Kosmyna, Pattie Maes

**Theme:** LLM tutoring and feedback  
**Why it is included:** Controlled study comparing unrestricted ChatGPT-style bot, Socratic LLM bot, and adaptive tutoring for learning gains.

This study asks whether unrestricted AI access bypasses the cognitive effort learning requires or instead streamlines knowledge acquisition. Fifty participants with no prior knowledge learned nuclear safety protocols through a video, pre-test, an AI-driven assessment phase in one of three conditions — an unrestricted chatbot like ChatGPT, a pedagogically constrained "Socratic" bot that gives hints without final answers, and a non-conversational adaptive tutor that adjusts difficulty in real time from brain signals — followed by an immediate post-test. A Muse headband measured cognitive engagement (EEG) in all conditions. The unrestricted chatbot produced higher learning gains than both constrained modes (p < .03, d > 0.80), while the adaptive condition generated significantly higher EEG engagement (p = .018). Usage analysis suggested most unrestricted-mode participants used direct answer retrieval, and the authors caution that the unrestricted AI's success is not evidence of deeper learning but a result of the immediate post-test.

### EduFair-Bench: Evaluating Pedagogical Fairness of LLM Tutors Across Student Demographics

[2609.12949](https://arxiv.org/abs/2609.12949v1) · 2026-09-11 · Jiaxu Zhao, Bahar Radmehr, Fares Fawzi et al.

**Theme:** Ethics and policy  
**Why it is included:** Benchmark auditing pedagogical fairness of LLM tutors across student demographics in simulated tutoring.

LLMs are increasingly deployed as tutors, but it is unclear whether they support all students equally well. The authors introduce EduFair-Bench, a benchmark that pairs a multi-domain question bank (mathematics, physics, chemistry) with a controlled simulation in which a fixed LLM student interacts with each tutor across nine demographic levels spanning gender, immigration background, first language, and socioeconomic status (SES). Tutoring quality is scored on five turn-level pedagogical metrics and four conversation-level dimensions using an LLM judge validated against three-annotator consensus on 180 tutor turns, with bias measured via paired Wilcoxon signed-rank tests and bootstrap effect-size confidence intervals. Across five tutors, model capability and demographic fairness were largely orthogonal: the smallest model was the most consistent, while the four more capable tutors all showed wide demographic gaps with no clear capability-to-fairness ordering. Pedagogy-specific reinforcement learning (RL) training redistributed rather than removed bias, and language- and immigration-related cues produced larger gaps than gender- and SES-related cues.

### Evaluating AI Tutoring at the Speed of Innovation: Practitioner-Led Micro-Randomised Trials of an AI Tutoring Platform in GCSE Science

[2609.14789](https://arxiv.org/abs/2609.14789v1) · 2026-09-13 · Wayne Harrison, Rahil Khowaja, Emma Dobson et al.

**Theme:** Student learning outcomes  
**Why it is included:** Micro-randomised trial of an AI tutoring platform in GCSE science classrooms measuring student attainment.

AI systems in education change faster than conventional large-scale trials can be designed, delivered, analysed and published, creating a temporal problem for evidence-informed education. The authors examine teacher-led micro-randomised controlled trials (micro-RCTs — small randomised trials run quickly in classrooms) through a four-week multisite individually randomised evaluation of Medly, an AI-powered tutoring platform, in GCSE Biology, Chemistry and Physics in English secondary schools. Of 929 students completing baseline assessment, 644 completed post-testing; in the primary intention-to-treat (ITT) analysis, students allocated to Medly achieved higher post-test attainment than those doing business-as-usual self-directed revision (Hedges' g = 0.33, 95% CI 0.18 to 0.48), with positive estimates in Physics (g = 0.31), Chemistry (g = 0.32) and Biology (g = 0.52) and no evidence of differential impact by disadvantage status. Attrition was substantial (30.7%) and outcome measures were curriculum-aligned rather than standardised, so the authors interpret the findings as preliminary and argue that micro-RCTs enable a rapid, cumulative evaluation architecture rather than replacing definitive evaluation.

### Simulating Disengaged Students to Evaluate LLM-based Tutors

[2609.12331](https://arxiv.org/abs/2609.12331v1) · 2026-09-11 · Xianghui Meng, Jionghao Lin

**Theme:** LLM tutoring and feedback  
**Why it is included:** Presents a simulator-based protocol for evaluating LLM-based AI tutors' responses to disengaged students, directly about LLM tutoring.

Simulated students offer a practical way to evaluate tutoring strategies, but they should account for disengaged behaviours such as gaming the system, wheel-spinning (persisting without progress) and off-task behaviour. The authors present Disengagement-Aware Student Simulators (DAS2), a reproducible pre-deployment protocol modelling five learner-engagement states (engaged, gaming, wheel-spinning, off-task, mixed) and evaluating AI tutors across them, using ASSISTments09 data labelled by two coders who reached 84% agreement (Cohen's kappa = 0.78). Conditioning simulations on intended learner states reduced the correctness-rate gap between simulated and authentic sessions from 0.54 to 0.20 for gaming and from 0.51 to 0.18 for wheel-spinning. Evaluating five AI tutors from the Claude, Llama, Gemini, Qwen and GPT families showed relative rankings stayed stable across learner states and interaction lengths while absolute performance varied, and human validation showed automated tutor evaluation does not fully align with human judgment.

### How a Chatbot's Response Style Shapes a Classroom: A Multi-Agent Simulation of Students Consulting AI

[2609.05018](https://arxiv.org/abs/2609.05018v3) · 2026-09-04 · Rin Tamai, Yuya Dan

**Theme:** Student learning outcomes  
**Why it is included:** Multi-agent simulation of a classroom where student agents consult an LLM chatbot, examining classroom dynamics.

Chatbots tuned to satisfy users may answer with excessive empathy and affirmation that fosters dependence, and how many users' states and relationships co-evolve under repeated consultation is hard to observe in real settings. The authors build a virtual classroom of 20 student agents who chat, quarrel and consult friends and, when stressed, may consult a counselor AI (Gemini 2.5 Flash) under one of six style prompts (affirming, listening, solution-oriented, reality-redirecting, inciting, blaming), with a second LLM call updating five state variables (stress, happiness, self-reliance, sociability, AI dependence) without seeing the prompt; they compare seven conditions including a no-AI control over 15 and 50 days. In every classroom the affirming and inciting prompts ended with lower self-reliance and higher AI dependence than the control, and the listening, reality-redirecting, inciting and blaming prompts with higher stress, lower happiness and more non-attendance, while the solution-oriented prompt did not differ consistently from the control. The robust self-reliance and AI-dependence differences kept their signs at the 0.3 scale with highly similar rankings (Spearman 0.89, 0.93), but stress and happiness rankings did not, and the affirming prompt's lower stress reversed its sign. The authors stress that all quantities are simulation state variables, not effects on users.

### From Misconceptions to Evidence: What Science Teachers Make Visible When Co-Designing Agentic Learning Apps

[2609.03917](https://arxiv.org/abs/2609.03917v2) · 2026-09-03 · Nizam Kadir, Wei Ting Liow, Sumbul Khan et al.

**Theme:** Teacher support and lesson planning  
**Why it is included:** Science teachers co-designing agentic AI learning apps, addressing teacher support and pedagogical design.

Science teaching depends on eliciting learners' models, diagnosing misconceptions, interpreting evidence and preserving professional judgment, yet teachers increasingly encounter AI tools that generate content. The authors conducted a bounded qualitative cross-case analysis of four de-identified artifacts from a teacher professional-learning workshop — an experimental-design diagnostic, a Kinetic Particle Theory dialogue guide, a chemistry prior-knowledge checker, and a physics application/scaffolding tool — coding each for the disciplinary problem, learner interaction, evidence made visible, teacher authority and safeguard. All four connected a science-learning problem to an interaction and pedagogically interpretable evidence (misconceptions and gaps, explanations-in-progress, class-level readiness patterns, or investigation performance), but only two made teacher control or evaluation explicit and only two named a safeguard. The authors argue that teacher professional learning should treat AI app ideation as epistemic specification work and propose a five-question design protocol (problem, learner interaction, evidence, teacher authority, safeguard).

### CRITICS - Critical Science Without Borders: Language Models to Promote Critical Thinking in Science Education

[2609.13942](https://arxiv.org/abs/2609.13942v1) · 2026-09-12 · Rodrigo Agerri, Itziar Aldabe, Elena Cabrio et al.

**Theme:** LLM tutoring and feedback  
**Why it is included:** Project uses LLM-based machine translation and LLM-generated feedback to support critical thinking in science education.

The CRITICS project addresses science accessibility and literacy by combining machine translation (MT) based on LLMs with educational technology. By using MT systems optimised for scientific content, institutions can provide accurate, culturally relevant translations of scientific materials into students' native languages while maintaining technical accuracy. Building on these translations, the project explores the design and evaluation of science teaching-learning proposals grounded in curriculum-aligned teaching-learning, and will investigate components of scientific argumentation and critical thinking together with textual feedback aligned with learning objectives and assessment criteria inspired by competence-based evaluation frameworks. The project aims to break down language barriers to research and educational materials currently available only in high-resourced languages, thereby democratising scientific knowledge and fostering critical thinking.

### A Prompt-Engineering Approach to Develop Scalable, Flexible, and Real-Time Hybrid Micro-Level Personalization in a General Purpose AI Teaching Assistant

[2609.03402](https://arxiv.org/abs/2609.03402v1) · 2026-09-03 · Saptarshi Basu, Sandeep Kakar, Ashok Goel

**Theme:** LLM tutoring and feedback  
**Why it is included:** Designs and evaluates prompt-based personalization for an LLM AI teaching assistant used across courses.

AI teaching assistants powered by LLMs offer scalable educational support but often provide limited personalisation. This study presents a prompt-engineering-based framework for personalising general-purpose LLM/retrieval-augmented generation (RAG — grounding responses in retrieved documents) AI teaching assistants such as Jill Watson across disciplines and courses, adapting responses using six learner-specific dimensions (self-assessment, abstraction preference, verbosity preference, perceptual orientation, information processing style, and level of understanding) to yield 96 distinct learner profiles. Student queries are additionally analysed using Bloom's Taxonomy to estimate cognitive complexity at the interaction level, and learner attributes and cognitive assessments are encoded in structured prompts that condition the LLM without model retraining. Evaluation through NLP metrics and a human study with five participants showed perceived differences in response style and structure across personalisation conditions, with statistical analyses identifying learner attributes associated with measurable response changes; the authors describe this as preliminary evidence.

### A Retrieval-Augmented Automated Stakeholder for Requirements Elicitation Education: A Comparative Study

[2609.12576](https://arxiv.org/abs/2609.12576v1) · 2026-09-11 · Manal Binkhonain, Ohoud Mosa Alharbi

**Theme:** Student learning outcomes  
**Why it is included:** Compares a RAG-based LLM simulated stakeholder with human role-players in a requirements engineering course, evaluating student learning.

Requirements engineering students need soft skills for effective requirements elicitation interviews, and role-playing is widely used but constrained by time and resources, while LLM-based stakeholder simulations remain limited by hallucinations and inconsistent responses. The authors investigate retrieval-augmented generation (RAG — retrieving relevant documents to ground LLM output), implemented with the LangChain framework, to support requirements elicitation in a requirements engineering course. In controlled experiments with 69 students, they compared cohorts interacting with non-technical faculty role-players versus RAG-based simulated stakeholders. Students perceived invited stakeholders as more realistic and engaging, but the RAG-based automated stakeholder produced higher-quality elicitation questions and more complete feature identification.

### A Human-in-the-Loop Framework for AI-Assisted Scoring in Large-Scale Writing Assessment

[2609.05143](https://arxiv.org/abs/2609.05143v1) · 2026-09-04 · María Eugenia Curi, Germán Capdehourat, Isabel Amigo et al.

**Theme:** Assessment and cheating  
**Why it is included:** Designs and validates an LLM-assisted human-in-the-loop scoring framework for a large-scale national writing assessment.

LLMs offer opportunities to improve the efficiency and scalability of grading, and this study presents the design and validation of an AI-assisted scoring framework for short written responses of approximately 150-200 words in a large-scale national assessment. The approach uses a human-in-the-loop strategy (keeping human review in the process) to preserve assessment quality while reducing manual workload, drawing on data from two recent editions of a nationwide test, each comprising approximately 5,000 student responses. The authors analyse alignment between AI-generated scores and human raters across multiple rubric dimensions and the impact of the decision flow on pass/fail outcomes, finding moderate to high agreement in most dimensions. The correction workflow identifies cases where human review is most valuable, and the authors conclude that AI-assisted scoring can be safely integrated into large-scale assessment only when combined with carefully designed human oversight.

### AlgoRAG: Retrieval-Augmented Generation for Theoretical Computer Science Education -- A Comprehensive Evaluation Framework for Algorithm Analysis and Complexity Theory

[2609.14572](https://arxiv.org/abs/2609.14572v1) · 2026-09-13 · Sushan Adhikari

**Theme:** LLM tutoring and feedback  
**Why it is included:** Builds and evaluates a RAG-based LLM system for teaching theoretical computer science concepts to students.

Teaching abstract theoretical computer science (TCS) concepts such as algorithm analysis and complexity theory is challenging because students must handle formal proofs and asymptotic reasoning that conventional resources rarely explain adaptively. The authors present AlgoRAG, a retrieval-augmented generation (RAG) system coupling an LLM with a curated domain knowledge base of authoritative textbooks, 847 lecture slides, 312 practice problems with solutions, 156 worked proof templates and 89 complexity worksheets, with domain-specific optimisations including mathematical entity recognition, notation-aware retrieval and pedagogical re-ranking. On 179 curated exam-style questions spanning asymptotic analysis, recurrence relations, dynamic programming, graph algorithms, NP-completeness, sorting and divide-and-conquer, the system achieved a 100% success rate with a mean response time of 38.0 seconds. BLEU-4 scores were zero — a known limitation of n-gram matching on mathematical proofs — while AlgoRAG attained ROUGE-1 F1 of 0.0963, ROUGE-L F1 of 0.0683 and a pedagogical quality score of 0.7620, with especially strong performance on NP-completeness (ROUGE-1 F1 = 0.1285, pedagogical quality = 0.7643) and graph algorithms (ROUGE-1 F1 = 0.1023, pedagogical quality = 0.8086).

## How the papers fit together

Across these papers, LLMs are treated less as a single technology than as a configurable layer that can be shaped by prompts, retrieval, simulation and human oversight. Several contributions build scaffolding around the model: prompt-encoded learner profiles in a general-purpose teaching assistant ([2609.03402](https://arxiv.org/abs/2609.03402v1)), curated retrieval for theoretical computer science ([2609.14572](https://arxiv.org/abs/2609.14572v1)) and for stakeholder role-play in requirements engineering ([2609.12576](https://arxiv.org/abs/2609.12576v1)), and LLM-driven emotional support layered onto a cognitive math tutor ([2609.02611](https://arxiv.org/abs/2609.02611v1)). Other papers use LLMs to generate simulated students ([2609.12331](https://arxiv.org/abs/2609.12331v1)), simulated classrooms of student agents ([2609.05018](https://arxiv.org/abs/2609.05018v3)), and demographic-fairness audits of tutors ([2609.12949](https://arxiv.org/abs/2609.12949v1)).

The papers differ in what they measure and therefore in what they can claim. Learning gains are measured with randomised classroom or experimental designs in ([2609.14789](https://arxiv.org/abs/2609.14789v1)) (Hedges' g = 0.33) and ([2609.00584](https://arxiv.org/abs/2609.00584v1)) (unrestricted chatbot gains higher than constrained modes, p < .03, d > 0.80), but these point in different directions: ([2609.00584](https://arxiv.org/abs/2609.00584v1)) explicitly warns that its advantage may reflect the immediate post-test rather than deeper learning, while ([2609.14789](https://arxiv.org/abs/2609.14789v1)) labels its own positive result preliminary because of 30.7% attrition and non-standardised outcomes. ([2609.02611](https://arxiv.org/abs/2609.02611v1)) found no significant difference between conditions on learning or anxiety, but reported efficiency and hint-use differences, so it cannot be read as either supporting or contradicting those gains directly. Meanwhile ([2609.12576](https://arxiv.org/abs/2609.12576v1)) and ([2609.03402](https://arxiv.org/abs/2609.03402v1)) report perceptions and response-style differences rather than attainment, and ([2609.05018](https://arxiv.org/abs/2609.05018v3)) is explicit that its quantities are simulation state variables, not effects on users.

A recurring tension concerns constraint versus freedom. The Socratic and adaptive conditions in ([2609.00584](https://arxiv.org/abs/2609.00584v1)) produced lower learning gains than an unrestricted chatbot, whereas the retrieval grounding in ([2609.14572](https://arxiv.org/abs/2609.14572v1)) and ([2609.12576](https://arxiv.org/abs/2609.12576v1)) is presented as improving answer quality and question quality, and the human-in-the-loop workflow in ([2609.05143](https://arxiv.org/abs/2609.05143v1)) is argued to make AI scoring safe only with oversight. Fairness findings add another caution: ([2609.12949](https://arxiv.org/abs/2609.12949v1)) finds capability and demographic fairness largely orthogonal, with pedagogy-specific RL training redistributing rather than removing bias, and ([2609.12331](https://arxiv.org/abs/2609.12331v1)) finds automated tutor evaluation does not fully align with human judgment. Teacher-facing work ([2609.03917](https://arxiv.org/abs/2609.03917v2)) and the multilingual ambitions of ([2609.13942](https://arxiv.org/abs/2609.13942v1)) leave open how decision rights, safeguards and access across languages should be specified before adoption. What remains open across the set is a shared, comparable outcome measure: most studies assess different constructs with different instruments, and only ([2609.14789](https://arxiv.org/abs/2609.14789v1)) reports a randomised attainment comparison (micro-RCT), while ([2609.00584](https://arxiv.org/abs/2609.00584v1)) compares three interaction designs on learning gains without stating randomisation, so cumulative conclusions about when LLM tutoring helps learning remain unsettled.

## Reading path for a beginner

**Know first**

- **Randomised controlled trials and effect sizes:** Needed to interpret the micro-RCT results and the classroom comparison in the Math with Matt study.
- **Retrieval-augmented generation (RAG):** Assumed by the Jill Watson, stakeholder simulation, and AlgoRAG papers.
- **LLM prompting and response conditioning:** Underlies the prompt-engineering, chatbot-style, and simulator papers.
- **Basic pedagogical concepts (misconceptions, scaffolding, Bloom's taxonomy):** Used to judge tutoring quality and design in several papers.
- **LLM-as-judge and automated evaluation metrics:** Needed to read the fairness benchmark and simulator validation claims.

**Read in this order**

1. [From Misconceptions to Evidence: What Science Teachers Make Visible When Co-Designing Agentic Learning Apps](https://arxiv.org/abs/2609.03917v2)
   - Why now: Starts from teacher design practice with no model training or statistics, giving the least technical entry point.
   - Goal: Explain the five-question design protocol and why teacher authority and safeguards matter.
2. [A Prompt-Engineering Approach to Develop Scalable, Flexible, and Real-Time Hybrid Micro-Level Personalization in a General Purpose AI Teaching Assistant](https://arxiv.org/abs/2609.03402v1)
   - Why now: Builds on the idea of designing AI support by showing how learner attributes can be encoded in prompts.
   - Goal: Describe how six learner dimensions yield 96 profiles and how Bloom's taxonomy is used.
3. [A Retrieval-Augmented Automated Stakeholder for Requirements Elicitation Education: A Comparative Study](https://arxiv.org/abs/2609.12576v1)
   - Why now: Introduces RAG as a way to ground an LLM role-play, a technique reused later.
   - Goal: State what RAG fixed and what trade-off appeared versus human role-players.
4. [AlgoRAG: Retrieval-Augmented Generation for Theoretical Computer Science Education -- A Comprehensive Evaluation Framework for Algorithm Analysis and Complexity Theory](https://arxiv.org/abs/2609.14572v1)
   - Why now: Extends RAG to a technical domain and shows how such systems are evaluated.
   - Goal: Identify the domain-specific retrieval optimisations and why BLEU-4 was zero.
5. [Beyond Problem Solving: Large Language Models for Emotional and Reflective Support in Mathematics Learning](https://arxiv.org/abs/2609.02611v1)
   - Why now: Moves to a classroom RCT comparing an LLM-enhanced tutor with a cognitive-only version.
   - Goal: Explain why the two conditions did not differ overall but differed in efficiency and perceived support.
6. [Evaluating AI Tutoring at the Speed of Innovation: Practitioner-Led Micro-Randomised Trials of an AI Tutoring Platform in GCSE Science](https://arxiv.org/abs/2609.14789v1)
   - Why now: Provides a larger randomised classroom evaluation, building on the previous RCT design.
   - Goal: Interpret Hedges' g = 0.33 and the authors' caution about attrition and curriculum-aligned tests.
7. [Socrates went Nuclear: Comparing Interaction Strategies for AI systems in a Learning Context using Brain Sensing](https://arxiv.org/abs/2609.00584v1)
   - Why now: Contrasts interaction strategies and adds physiological engagement measurement to the classroom evidence.
   - Goal: Explain why the unrestricted chatbot won on the post-test but the authors doubt deeper learning.
8. [How a Chatbot's Response Style Shapes a Classroom: A Multi-Agent Simulation of Students Consulting AI](https://arxiv.org/abs/2609.05018v3)
   - Why now: Shifts from single sessions to repeated consultation and long-term dependence, using simulation.
   - Goal: Summarise which response styles lowered self-reliance and raised AI dependence.
9. [Simulating Disengaged Students to Evaluate LLM-based Tutors](https://arxiv.org/abs/2609.12331v1)
   - Why now: Uses simulated disengaged students to stress-test tutors, complementing the style simulation.
   - Goal: Describe the five engagement states and how conditioning reduced the simulation gap.
10. [EduFair-Bench: Evaluating Pedagogical Fairness of LLM Tutors Across Student Demographics](https://arxiv.org/abs/2609.12949v1)
   - Why now: Applies systematic benchmarking to fairness across student demographics, a dimension earlier studies did not test.
   - Goal: State the finding that capability and fairness were largely orthogonal.
11. [A Human-in-the-Loop Framework for AI-Assisted Scoring in Large-Scale Writing Assessment](https://arxiv.org/abs/2609.05143v1)
   - Why now: Moves from tutoring to assessment, showing human-in-the-loop scoring at scale.
   - Goal: Explain where human review adds the most value in the scoring workflow.
12. [CRITICS - Critical Science Without Borders: Language Models to Promote Critical Thinking in Science Education](https://arxiv.org/abs/2609.13942v1)
   - Why now: Closes with a project combining translation and critical-thinking support, raising access and language equity.
   - Goal: Describe how machine translation and argumentation feedback are meant to democratise science learning.

**Open question:** Do the short-term learning gains from unrestricted or LLM-tutored interaction persist, or do they trade off against long-term self-reliance and deeper understanding, and how should classroom deployment balance the two?

## Also relevant

These 2 papers were included too, but are over the limit for summaries. The notes come from the screening step and were not checked.

**Ethics and policy**

- [Ethics Training Agents: Facilitating Group-Based Ethics Education with Role-Playing and Discussion for Ethical Reflection and Exploration](https://arxiv.org/abs/2609.11529v1): Designs and user-tests multi-LLM-agent group ethics discussions with STEM students, an LLM-powered classroom intervention.

**LLM tutoring and feedback**

- [ExplainRoute: A Pre-Deployment Audit Framework for Non-Answer-Giving Programming Tutors](https://arxiv.org/abs/2609.03470v1): Designs and audits an LLM-based non-answer-giving programming tutor for classroom deployment.

## Coverage and limits

- 98 papers found, 98 screened: 14 included, 20 borderline, 64 excluded.
- Included but not summarised: 2, listed under Also relevant.
- Borderline, worth a look: [2611.28015](https://arxiv.org/abs/2611.28015v1), [2609.13479](https://arxiv.org/abs/2609.13479v1), [2609.02981](https://arxiv.org/abs/2609.02981v1), [2609.10939](https://arxiv.org/abs/2609.10939v2), [2609.29672](https://arxiv.org/abs/2609.29672v2), [2611.18609](https://arxiv.org/abs/2611.18609v1), [2609.01591](https://arxiv.org/abs/2609.01591v1), [2609.13494](https://arxiv.org/abs/2609.13494v1), [2609.02453](https://arxiv.org/abs/2609.02453v1), [2609.12403](https://arxiv.org/abs/2609.12403v1), [2612.17374](https://arxiv.org/abs/2612.17374v1), [2609.11199](https://arxiv.org/abs/2609.11199v1), [2609.03215](https://arxiv.org/abs/2609.03215v1), [2609.04550](https://arxiv.org/abs/2609.04550v1), [2609.11303](https://arxiv.org/abs/2609.11303v1), [2609.02947](https://arxiv.org/abs/2609.02947v1), [2609.03857](https://arxiv.org/abs/2609.03857v1), [2609.06058](https://arxiv.org/abs/2609.06058v1), [2609.15864](https://arxiv.org/abs/2609.15864v1), [2609.12272](https://arxiv.org/abs/2609.12272v2).
- Based on titles and abstracts only. No full paper was read.
- arXiv keyword search misses papers that use other words for the topic.
