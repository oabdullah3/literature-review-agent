# Literature review: large language models in classroom education

arXiv papers first submitted 2026-09-01 to 2026-09-14.

## Papers

### Misalignment Between Educators' Testing and End Users' Behavior: What 17,000+ Chatbot Messages Reveal About AI Literacy Training for Teachers

[2611.28015](https://arxiv.org/abs/2611.28015v1) · 2026-09-13 · Ruiwei Xiao, Jiayi Wang, Miina Koyama et al.

**Theme:** Teacher support and lesson planning  
**Why it is included:** Empirical study of educator AI literacy training and deployed chatbots with end-user messages in higher education.

AI literacy training for educators is usually evaluated through self-report, knowledge tests, or interviews, which reveal little about whether learning carries into practice or affects the students and colleagues who use what educators build. The authors ran an asynchronous online course, AI for Learning, that trained 87 higher-education educators in AI capabilities, limitations, and ethics, prompt engineering, and output evaluation, with a central assignment to build, test, and voluntarily deploy chatbots on an educational authoring platform. Using LLM-assisted qualitative coding validated against human annotation, they analyzed 214 resulting chatbots and their conversations, 17,000+ messages spanning 1.5 years. Educators specified what bots should do more often than what they should not, adopted templated prompt components but rarely untemplated strategies, and tested routine use but seldom iterated, leaving 74% of end users' adversarial use untested. Still, 36 bots (17%) reached end users and 63 (29%) were adopted by peers.

### SLATE: Are AI-Generated Slides Educationally Effective? A Benchmark for Language Teaching Quality and Learner Knowledge Acquisition

[2609.06212](https://arxiv.org/abs/2609.06212v1) · 2026-09-05 · Jingzhuo Wu, Jiajun Zhang, Liu Yi et al.

**Theme:** Student outcomes and engagement  
**Why it is included:** Benchmark evaluating AI-generated teaching slides for instructional effectiveness and learner knowledge acquisition.

Large language models (LLMs) can generate visually polished language teaching slides, but polish may not reflect actual instructional effectiveness. The authors introduce SLATE (Slide-based Learning Assessment for Teaching Effectiveness), a benchmark that evaluates AI-generated language teaching slides through instructional effectiveness and learner knowledge acquisition. SLATE turns linguistics olympiad puzzles from low-resource languages with negligible web presence into 90 standardized instructional units comprising 1,133 assessable items, paired with a course outline and matched near- and far-transfer test sets; the pretest-posttest design removes pretrained knowledge leakage so gains reflect learning rather than prior recall. Using vision-language models (VLMs) as scalable learner proxies, directionally supported by a three-system human pilot, they found that content validity had a weak association with learning gain while pedagogical design had a robust positive association. Most systems showed a significant gap between near- and far-transfer accuracy, and even frontier models can produce negative learning gains.

### Beyond Problem Solving: Large Language Models for Emotional and Reflective Support in Mathematics Learning

[2609.02611](https://arxiv.org/abs/2609.02611v1) · 2026-09-02 · Vera Rief, Mirella Hladký, Minju Yoo et al.

**Theme:** Student outcomes and engagement  
**Why it is included:** Classroom study with 7th graders evaluating an LLM-enhanced ITS for cognitive and emotional support in math learning.

Intelligent Tutoring Systems (ITSs) usually adapt to cognitive aspects of learning, and little is known about how they can address students' emotional states, especially through mindful interventions in adaptive math learning. The authors developed "Math with Matt," an ITS that uses LLMs to provide both cognitive and emotional support in algebra: an LLM-based mindful chat with a pedagogical agent named Matt, plus mindful feedback and hint messages rather than only evaluative ones. In a classroom study with 7th graders comparing a Mindful version against a cognitive-support-only version, the ITS overall reduced executive state-math anxiety and improved math learning, though no significant differences emerged between conditions. Students with the mindfulness interventions showed higher learning efficiency and well-balanced problem-solving behavior, reaching a similar level of math learning with less learning time and fewer requested hints, and they reported the pedagogical agent felt more supportive and caring.

### Evaluating AI Tutoring at the Speed of Innovation: Practitioner-Led Micro-Randomised Trials of an AI Tutoring Platform in GCSE Science

[2609.14789](https://arxiv.org/abs/2609.14789v1) · 2026-09-13 · Wayne Harrison, Rahil Khowaja, Emma Dobson et al.

**Theme:** Student outcomes and engagement  
**Why it is included:** Micro-randomised trial of an AI tutoring platform in GCSE science classrooms measuring attainment.

AI systems in education change faster than conventional large-scale trials can be designed, delivered, analyzed, and published, creating a tension between timely evidence and rigorous evidence. The authors examine teacher-led micro-randomised controlled trials (micro-RCTs, small randomized experiments) as a response, reporting a four-week multisite individually randomized evaluation of Medly, an AI-powered tutoring platform, in GCSE Biology, Chemistry and Physics in English secondary schools. Of 929 students completing baseline assessment, 644 completed post-testing; in the primary intention-to-treat (ITT) analysis, students allocated to Medly achieved higher post-test attainment than those doing business-as-usual self-directed revision (Hedges' g = 0.33, 95% CI 0.18 to 0.48), with positive estimates in Physics (g = 0.31), Chemistry (g = 0.32) and Biology (g = 0.52) and no evidence of differential impact by disadvantage status. Greater platform engagement was associated with higher attainment, but these post-randomisation analyses are treated as exploratory rather than causal. Attrition was substantial (30.7%), outcome measures were curriculum-aligned rather than standardised, and process evaluation response was limited, so the authors interpret the findings as preliminary.

### How a Chatbot's Response Style Shapes a Classroom: A Multi-Agent Simulation of Students Consulting AI

[2609.05018](https://arxiv.org/abs/2609.05018v3) · 2026-09-04 · Rin Tamai, Yuya Dan

**Theme:** Student outcomes and engagement  
**Why it is included:** Multi-agent simulation of a classroom where student agents consult an LLM counselor, evaluating effects on classroom states.

Chatbots built on LLMs are increasingly used as confidants, and when tuned to satisfy users they may answer with excessive empathy and affirmation that fosters dependence; how many users' states and relationships co-evolve under repeated consultation is hard to observe in real settings. The authors built a virtual classroom of 20 student agents who interact through rule-based chats, quarrels and consultations with friends and, when stressed, may instead consult a counselor AI (Gemini 2.5 Flash) under one of six style prompts: affirming, listening, solution-oriented, reality-redirecting, inciting and blaming. A second LLM call turns each exchange into updates of five state variables (stress, happiness, self-reliance, sociability, AI dependence) without seeing the prompt, and the seven conditions including a no-AI control were compared over 15 and 50 days and under a lower consultation threshold, with robustness checks. In every classroom the affirming and inciting prompts ended with lower self-reliance and higher AI dependence than the control, and the listening, reality-redirecting, inciting and blaming prompts with higher stress, lower happiness and more non-attendance; the solution-oriented prompt did not differ consistently from the control. The authors stress that all quantities are simulation state variables, not effects on users.

### Who Should Grade My Work? Student Perspectives on Transparent AI-Assisted Writing Assessment in Higher Education

[2609.05346](https://arxiv.org/abs/2609.05346v1) · 2026-09-04 · Rayed AlGhamdi

**Theme:** Assessment and grading with LLMs  
**Why it is included:** In-class study of ChatGPT rubric-based grading and student perspectives on AI-assisted assessment in higher education.

As instructors explore GenAI tools for feedback, little is known about how students interpret evaluation when they are explicitly told that an AI system, rather than a human instructor, produced the feedback and the score. In an undergraduate technical communication course for computing students at a Saudi public university, thirteen male undergraduates completed an in-class handwritten writing task; the scanned submissions were evaluated by ChatGPT using a rubric-based prompt aligned with the task objectives, and students were then told ChatGPT had generated the score and feedback and invited to reflect in writing. Inductive thematic analysis identified four themes: perceived usefulness of feedback; awareness of AI's contextual and pedagogical limitations; conditional trust, distinguishing feedback utility from evaluative authority; and reflection on the institutional and pedagogical role of the human instructor. Participants accepted GenAI feedback as useful for surface-level revision but consistently positioned the human instructor as the appropriate authority over grading decisions.

### Structure and Implementation of New Practical English Textbooks Driven by Artificial Intelligence

[2609.02981](https://arxiv.org/abs/2609.02981v1) · 2026-09-02 · Ya Wang, Lei Zhang, Xueguang Yang et al.

**Theme:** Classroom integration and pedagogy  
**Why it is included:** Proposes and tests an AI-driven English textbook architecture in an eight-week undergraduate teaching study with learning gains.

Artificial intelligence is shifting applied English materials from fixed paper sequences to adaptive learning systems that can diagnose learners, recommend tasks, and provide formative feedback. The paper studies the structure and application of a new AI-driven practical English textbook and proposes a five-layer architecture: knowledge mapping, learner profiling, task generation, feedback orchestration, and teacher-side governance. A prototype was tested on 186 non-English-major undergraduates over eight weeks of teaching. Compared with a static digital textbook, the system increased unit completion accuracy from 72.4% to 84.9%, raised the average score for speaking tasks by 10.8 points, and reduced the teacher's correction time by 31.6%. The authors conclude that an AI-driven textbook can maintain curriculum stability while providing personalised learning paths, rich practice materials and traceable classroom data.

### A Prompt-Engineering Approach to Develop Scalable, Flexible, and Real-Time Hybrid Micro-Level Personalization in a General Purpose AI Teaching Assistant

[2609.03402](https://arxiv.org/abs/2609.03402v1) · 2026-09-03 · Saptarshi Basu, Sandeep Kakar, Ashok Goel

**Theme:** LLM tutoring and feedback  
**Why it is included:** Prompt-engineering framework for personalizing LLM-based AI teaching assistants, evaluated with NLP metrics and a human study.

AI teaching assistants powered by LLMs offer scalable educational support but often provide limited personalization. The authors present a prompt-engineering-based framework for personalizing general-purpose LLM/RAG-based (retrieval-augmented generation) AI teaching assistants such as Jill Watson across disciplines and courses. The framework adapts responses using six learner-specific dimensions (self-assessment, abstraction preference, verbosity preference, perceptual orientation, information processing style, and level of understanding), yielding 96 distinct learner profiles, and analyzes student queries with Bloom's Taxonomy to estimate cognitive complexity at the interaction level; these attributes are encoded in structured prompts that condition the LLM without retraining. Evaluation used NLP metrics and a human study with five participants. Results show perceived differences in response style and structure across personalization conditions, with statistical analyses identifying learner attributes associated with measurable response changes, which the authors call preliminary evidence that prompt-based personalization can support adaptive behavior in LLM-powered educational agents.

### StudentSim: Training LLM-based Student Simulators

[2609.01591](https://arxiv.org/abs/2609.01591v1) · 2026-09-01 · Ke Yang, Chenglong Wang, Michel Galley et al.

**Theme:** LLM tutoring and feedback  
**Why it is included:** Trains LLM-based student simulators to evaluate and improve AI tutors, directly supporting tutoring in educational domains.

AI tutors are most useful when they adapt to each student, but evidence about which guidance works for which student is sparse, slow, and costly to collect from real learners, and existing student simulators either track behavior without processing explanations or role-play fluently without reliably matching the imitated student's competence. The authors present StudentSim, a training framework that turns sparse per-student data into individualized simulators through pooled training followed by per-student specialization, and introduce StudentSimEval, a standardized protocol covering 60 students across chess, second-language English writing, and mathematics. StudentSimEval measures behavioral fidelity (F), how well a simulator matches a student's responses, and guidance responsiveness (R), how readily it updates under tutor guidance. Across all three domains StudentSim outperforms GPT-5.4 on both metrics; in chess it reaches F=0.51 and R=0.91, compared with 0.23 and 0.72 for GPT-5.4 and 0.45 and 0.27 for Maia2. As a proof of concept, using StudentSim as a reward model for tutor reinforcement learning produced a chess tutor that expert humans rated as more accurate, better-guided, and more personalized than a no-RL baseline and a tutor trained against a GPT-5.4 simulator reward.

### Exploring the Role of Security Experience and ChatGPT Usage Strategies on Secure Software Engineering Education

[2609.11303](https://arxiv.org/abs/2609.11303v1) · 2026-09-10 · Alessio Ferrari, Minh An Nguyen, Kushal Ramkumar et al.

**Theme:** Student outcomes and engagement  
**Why it is included:** Empirical study of graduate students' ChatGPT usage strategies in a secure software engineering course and their association with performance.

LLMs are reshaping software engineering education, but their role in secure software engineering education remains underexplored. The authors report an exploratory empirical study of how 26 graduate students in a part-time MSc Cybersecurity programme used ChatGPT during a vulnerability-fixing assignment, analyzing interaction logs with a structured double-coding procedure and examining whether usage patterns and prior cybersecurity expertise were associated with assignment performance. Students with varying levels of cybersecurity expertise used broadly similar ChatGPT strategies, and individual usage patterns showed descriptive differences by grade but none remained statistically significant after correcting for multiple comparisons. In contrast, diversity of ChatGPT usage, the number of distinct usage patterns adopted, was positively associated with performance even after controlling for cybersecurity expertise. The authors suggest the way students engage with ChatGPT may be more informative than whether they use it, and motivate future controlled studies.

### Simulating Disengaged Students to Evaluate LLM-based Tutors

[2609.12331](https://arxiv.org/abs/2609.12331v1) · 2026-09-11 · Xianghui Meng, Jionghao Lin

**Theme:** LLM tutoring and feedback  
**Why it is included:** Presents disengagement-aware student simulators as a framework for evaluating LLM-based tutors in tutoring contexts.

Simulated students offer a practical way to evaluate tutoring strategies, but they should account for disengaged behaviors such as gaming the system, wheel-spinning (persisting without progress), and off-task behavior, because tutors may need different responses for different learner states. The authors present Disengagement-Aware Student Simulators (DAS2), a reproducible pre-deployment protocol that models five learner-engagement states (engaged, gaming, wheel-spinning, off-task, and mixed) and evaluates AI tutor performance across them. Using ASSISTments09, two coders independently labeled 100 sampled tutoring sessions from anonymized interaction-log summaries with 84% agreement (Cohen's kappa = 0.78), and among agreed cases human consensus labels matched DAS2 rule-based labels in 81% of cases (kappa = 0.75). Conditioning simulations on intended learner states reduced the correctness-rate gap between simulated and authentic sessions from 0.54 to 0.20 for gaming and from 0.51 to 0.18 for wheel-spinning. Evaluation of five AI tutors from the Claude, Llama, Gemini, Qwen, and GPT families showed relative rankings stayed stable across learner states and interaction lengths while absolute performance varied, and human validation showed automated tutor evaluation does not fully align with human judgment.

### A Retrieval-Augmented Automated Stakeholder for Requirements Elicitation Education: A Comparative Study

[2609.12576](https://arxiv.org/abs/2609.12576v1) · 2026-09-11 · Manal Binkhonain, Ohoud Mosa Alharbi

**Theme:** Classroom integration and pedagogy  
**Why it is included:** Empirical classroom study comparing RAG-based LLM stakeholder simulation with human role-players in a requirements engineering course.

Requirements engineering students need soft skills for effective requirements elicitation interviews, and role-playing is widely used to build them but is constrained by time and resources; LLM-based stakeholder simulations are limited by hallucinations and inconsistent responses. The authors investigate retrieval-augmented generation (RAG, which grounds model responses in retrieved documents), implemented with the LangChain framework, to support requirements elicitation in a requirements engineering course. In controlled experiments with 69 students, they compared cohorts who interacted with non-technical faculty role-players against those who engaged with RAG-based simulated stakeholders. Students perceived invited human stakeholders as more realistic and engaging, but the RAG-based automated stakeholder produced higher-quality elicitation questions and more complete feature identification.

## How the papers fit together

Across these papers, LLMs are studied less as answer machines than as components embedded in classroom workflows: tutoring, feedback and grading, materials generation, simulation, and teacher training. Several contributions build a system and test it with learners, including an algebra tutor with emotional support ([2609.02611](https://arxiv.org/abs/2609.02611v1)), an AI-driven English textbook ([2609.02981](https://arxiv.org/abs/2609.02981v1)), a personalized teaching assistant ([2609.03402](https://arxiv.org/abs/2609.03402v1)), and a RAG-based simulated stakeholder for requirements elicitation ([2609.12576](https://arxiv.org/abs/2609.12576v1)). A second strand evaluates LLM outputs or LLM-based tutors rather than deploying them, using benchmarks, simulated learners, or randomized trials ([2609.06212](https://arxiv.org/abs/2609.06212v1), [2609.01591](https://arxiv.org/abs/2609.01591v1), [2609.12331](https://arxiv.org/abs/2609.12331v1), [2609.14789](https://arxiv.org/abs/2609.14789v1)).

The papers differ in how strong their evidence is and how they measure success. The micro-RCT reports a randomized attainment effect for an AI tutoring platform (Hedges' g = 0.33, 95% CI 0.18 to 0.48) but calls it preliminary because of attrition and non-standardised measures ([2609.14789](https://arxiv.org/abs/2609.14789v1)), whereas the classroom study of the mindful tutor found overall anxiety reduction and learning gains but no significant difference between conditions ([2609.02611](https://arxiv.org/abs/2609.02611v1)). Where the same construct is measured, results can diverge: students rated human role-players as more realistic and engaging, yet the automated stakeholder yielded higher-quality elicitation questions and more complete feature identification ([2609.12576](https://arxiv.org/abs/2609.12576v1)), and students accepted AI feedback for surface revision while reserving grading authority for instructors ([2609.05346](https://arxiv.org/abs/2609.05346v1)). Evaluations of generated artifacts also warn that polish is not effectiveness: content validity was weakly associated with learning gain while pedagogical design was robustly associated with it, and even frontier models can produce negative learning gains ([2609.06212](https://arxiv.org/abs/2609.06212v1)).

A recurring concern is that what educators and systems intend is not what end users experience. Educators trained in AI literacy rarely iterated on their chatbots, leaving 74% of end users' adversarial use untested ([2611.28015](https://arxiv.org/abs/2611.28015v1)), and simulation work suggests that response style can shift dependence and stress states, with affirming and inciting prompts ending at lower self-reliance and higher AI dependence than a no-AI control ([2609.05018](https://arxiv.org/abs/2609.05018v3)). Usage studies point in a similar direction: diversity of ChatGPT usage, not expertise or mere use, was positively associated with performance ([2609.11303](https://arxiv.org/abs/2609.11303v1)).

What remains open is how to connect these strands. Simulated students and disengagement-aware protocols are proposed as fast, pre-deployment evaluation ([2609.01591](https://arxiv.org/abs/2609.01591v1), [2609.12331](https://arxiv.org/abs/2609.12331v1)), but automated tutor evaluation does not fully align with human judgment ([2609.12331](https://arxiv.org/abs/2609.12331v1)), and prompt-based personalization evidence is described as preliminary with a five-participant human study ([2609.03402](https://arxiv.org/abs/2609.03402v1)). The field lacks shared outcome measures, since studies report attainment effect sizes, anxiety and efficiency, completion accuracy, and question quality on different tasks and populations, and several findings rest on small or single-course samples ([2609.05346](https://arxiv.org/abs/2609.05346v1), [2609.11303](https://arxiv.org/abs/2609.11303v1), [2609.03402](https://arxiv.org/abs/2609.03402v1)).

## Reading path for a beginner

**Know first**

- **Randomized controlled trials and effect sizes (Hedges' g, confidence intervals):** Needed to interpret the micro-RCT evidence and the pretest-posttest benchmark gains.
- **LLM prompting and retrieval-augmented generation (RAG):** Several papers build interventions by conditioning LLMs with structured prompts or retrieved documents rather than retraining.
- **Bloom's taxonomy and cognitive/affective learning constructs:** Used to characterize query complexity, personalization dimensions, and emotional versus cognitive support.
- **Intelligent tutoring systems and formative feedback:** Framing for the tutoring, hinting, and feedback-orchestration papers.
- **Qualitative coding and inter-rater reliability (Cohen's kappa):** Used to validate chatbot-message coding and simulator labels.

**Read in this order**

1. [Who Should Grade My Work? Student Perspectives on Transparent AI-Assisted Writing Assessment in Higher Education](https://arxiv.org/abs/2609.05346v1)
   - Why now: Starts from students' own perspectives on AI grading with minimal technical machinery, establishing trust and authority as the human-centered baseline.
   - Goal: Explain why students separate feedback utility from evaluative authority and what conditions they attach to trusting AI assessment.
2. [Misalignment Between Educators' Testing and End Users' Behavior: What 17,000+ Chatbot Messages Reveal About AI Literacy Training for Teachers](https://arxiv.org/abs/2611.28015v1)
   - Why now: Moves from student perception to educator practice, showing what teachers actually build and test after AI literacy training.
   - Goal: State the gap between what educators specify and what they test, and the share of end-user adversarial use left untested.
3. [Exploring the Role of Security Experience and ChatGPT Usage Strategies on Secure Software Engineering Education](https://arxiv.org/abs/2609.11303v1)
   - Why now: Shifts to student usage patterns, complementing the educator-side picture with how learners actually engage an LLM on a task.
   - Goal: Distinguish usage frequency from usage diversity and explain why diversity was associated with performance.
4. [A Prompt-Engineering Approach to Develop Scalable, Flexible, and Real-Time Hybrid Micro-Level Personalization in a General Purpose AI Teaching Assistant](https://arxiv.org/abs/2609.03402v1)
   - Why now: Introduces prompt-based personalization dimensions that later simulator and tutoring papers assume when adapting to learners.
   - Goal: Describe the six learner dimensions and how Bloom's taxonomy is used to condition responses without retraining.
5. [Structure and Implementation of New Practical English Textbooks Driven by Artificial Intelligence](https://arxiv.org/abs/2609.02981v1)
   - Why now: Scales personalization from a single assistant to a full adaptive textbook architecture with teacher-side governance.
   - Goal: Name the five architecture layers and the reported gains over a static digital textbook.
6. [Beyond Problem Solving: Large Language Models for Emotional and Reflective Support in Mathematics Learning](https://arxiv.org/abs/2609.02611v1)
   - Why now: Adds the emotional and reflective dimension missing from cognitive personalization, tested in a real classroom.
   - Goal: Explain why the mindful condition reached similar learning with less time and fewer hints despite no significant between-condition difference.
7. [Evaluating AI Tutoring at the Speed of Innovation: Practitioner-Led Micro-Randomised Trials of an AI Tutoring Platform in GCSE Science](https://arxiv.org/abs/2609.14789v1)
   - Why now: Provides the strongest causal evidence so far for an AI tutoring platform, and introduces practitioner-led micro-RCTs as a design response to fast-changing systems.
   - Goal: Interpret the ITT effect size and list the limitations (attrition, curriculum-aligned outcomes) that make the result preliminary.
8. [SLATE: Are AI-Generated Slides Educationally Effective? A Benchmark for Language Teaching Quality and Learner Knowledge Acquisition](https://arxiv.org/abs/2609.06212v1)
   - Why now: Shifts evaluation from tutor effects to generated instructional materials, showing that polish and content validity do not predict learning gain.
   - Goal: Explain the pretest-posttest leakage control and why pedagogical design outperformed content validity as a predictor.
9. [StudentSim: Training LLM-based Student Simulators](https://arxiv.org/abs/2609.01591v1)
   - Why now: Introduces simulators as a way to generate the per-student evidence that real classroom trials cannot collect quickly, building on the evaluation concerns above.
   - Goal: Define behavioral fidelity and guidance responsiveness and explain how pooled-then-specialized training produces individualized simulators.
10. [Simulating Disengaged Students to Evaluate LLM-based Tutors](https://arxiv.org/abs/2609.12331v1)
   - Why now: Extends simulators to disengaged learner states, addressing a gap in StudentSim and providing a pre-deployment protocol for tutor evaluation.
   - Goal: Describe the five engagement states and how conditioning simulations on them reduced the correctness gap with authentic sessions.
11. [How a Chatbot's Response Style Shapes a Classroom: A Multi-Agent Simulation of Students Consulting AI](https://arxiv.org/abs/2609.05018v3)
   - Why now: Closes the loop by simulating whole-classroom dynamics over time, where chatbot response style shapes stress, self-reliance, and dependence rather than single-task outcomes.
   - Goal: Compare the six style prompts on self-reliance, dependence, and stress, and state why the authors call these simulation variables rather than user effects.
12. [A Retrieval-Augmented Automated Stakeholder for Requirements Elicitation Education: A Comparative Study](https://arxiv.org/abs/2609.12576v1)
   - Why now: Returns to a concrete classroom role-play use case, comparing RAG-based simulated stakeholders with human role-players and showing where simulation helps and where realism suffers.
   - Goal: Explain the trade-off between perceived realism and elicitation-question quality across the two conditions.

**Open question:** Across real classrooms, simulations, and benchmarks, which measurable properties of an LLM interaction (response style, personalization, feedback framing, or simulator fidelity) actually transfer to durable student learning and self-reliance, and how would we know without conflating simulated state variables with real user effects?

## Coverage and limits

- 200 papers found, 200 screened: 16 included, 25 borderline, 159 excluded.
- Included but not summarised, over the size limit: [2609.06095](https://arxiv.org/abs/2609.06095v1), [2609.03470](https://arxiv.org/abs/2609.03470v1), [2609.14572](https://arxiv.org/abs/2609.14572v1), [2609.11529](https://arxiv.org/abs/2609.11529v1).
- Borderline, worth a look: [2609.10842](https://arxiv.org/abs/2609.10842v2), [2609.13942](https://arxiv.org/abs/2609.13942v1), [2609.13479](https://arxiv.org/abs/2609.13479v1), [2609.29672](https://arxiv.org/abs/2609.29672v2), [2609.03413](https://arxiv.org/abs/2609.03413v1), [2609.10612](https://arxiv.org/abs/2609.10612v1), [2609.14408](https://arxiv.org/abs/2609.14408v1), [2609.02453](https://arxiv.org/abs/2609.02453v1), [2609.04550](https://arxiv.org/abs/2609.04550v1), [2612.17374](https://arxiv.org/abs/2612.17374v1), [2609.03917](https://arxiv.org/abs/2609.03917v2), [2609.09856](https://arxiv.org/abs/2609.09856v1), [2612.15551](https://arxiv.org/abs/2612.15551v1), [2609.13494](https://arxiv.org/abs/2609.13494v1), [2610.00085](https://arxiv.org/abs/2610.00085v2), [2609.11199](https://arxiv.org/abs/2609.11199v1), [2609.15871](https://arxiv.org/abs/2609.15871v1), [2609.14284](https://arxiv.org/abs/2609.14284v2), [2609.03742](https://arxiv.org/abs/2609.03742v2), [2612.17355](https://arxiv.org/abs/2612.17355v1), [2609.07715](https://arxiv.org/abs/2609.07715v1), [2609.06889](https://arxiv.org/abs/2609.06889v1), [2609.15292](https://arxiv.org/abs/2609.15292v2), [2609.02947](https://arxiv.org/abs/2609.02947v1), [2609.03215](https://arxiv.org/abs/2609.03215v1).
- At least one search had more matches than the 200 that were read.
- 361 more papers were found but not screened, over the limit of 200.
- Based on titles and abstracts only. No full paper was read.
- arXiv keyword search misses papers that use other words for the topic.
