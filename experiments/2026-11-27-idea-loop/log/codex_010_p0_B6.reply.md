# Phase 0 research map — B6

This map covers publications I could verify from the six author groups. The group column identifies the seed paper that led to each source. I included substantive revisions and conference publications from 2025–2026, and flagged earlier preprints where relevant. I used the two local notes to define the comparison and searched by author, affiliation, and publication title. The read statuses reflect the sections I examined. The failure inventories are limited to those sections, so appendix coverage is incomplete.

| ID | Title | Group | Read status |
|---|---|---|---|
| 2605.20874v1 | Governance by Construction for Generalist Agents | JevAct | read in part |
| 2410.06703v7 | ST-WebAgentBench: A Benchmark for Evaluating Safety and Trustworthiness in Web Agents | JevAct | read in part |
| 2510.23856v2 | From Benchmarks to Business Impact: Deploying IBM Generalist Agent in Enterprise Production | JevAct | read in part |
| 2503.01861v3 | Towards Enterprise-Ready Computer Using Generalist Agent | JevAct | read in part |
| 2601.00516v1 | Trajectory Guard — A Lightweight, Sequence-Aware Model for Real-Time Anomaly Detection in Agentic AI | False success | read in part |
| 2601.00513v1 | When Small Models Are Right for Wrong Reasons: Process Verification for Trustworthy Agents | False success | read in part |
| 2607.18257v2 | Assistant or Actor? Student Trust, Control, and Delegation Regret When Using a General-Purpose AI Agent | DelegationBench | read in part |
| 2510.04465v3 | Autonomy Reshapes How Personalization Affects Privacy Concerns and Trust in LLM Agents | AuthorizationBench | read in part |
| 2604.04918v2 | Comparing Human Oversight Strategies for Computer-Use Agents | AuthorizationBench | read in part |
| 2509.10723v1 | Dark Patterns Meet GUI Agents: LLM Agent Susceptibility to Manipulative Interfaces and the Role of Human Oversight | AuthorizationBench | read in part |
| 2504.11281v1 | The Obvious Invisible Threat: LLM-Powered GUI Agents’ Vulnerability to Fine-Print Injections | AuthorizationBench | read in part |
| 2411.01344v3 | Privacy Leakage Overshadowed by Views of AI: A Study on Human Oversight of Privacy in Language Model Agent | AuthorizationBench | read in part |
| 2608.09164v2 | CIDER: A Dataset of Contextual Disclosure Boundaries for Privacy Preference Alignment | AuthorizationBench | read in part |
| 2509.21712v2 | Not My Agent, Not My Boundary? Elicitation of Personal Privacy Boundaries in AI-Delegated Information Sharing | AuthorizationBench | read in part |
| 2504.17934v2 | Toward a Human-Centered Evaluation Framework for Trustworthy LLM-Powered GUI Agents | AuthorizationBench | read in part |
| 2409.00138v3 | PrivacyLens: Evaluating Privacy Norm Awareness of Language Models in Action | AuthorizationBench | read in part |

### Author coverage

| Group | Authors with a qualifying source in the map | No further qualifying source verified |
|---|---|---|
| JevAct | Iftach Shoham, Offer Akrabi, Ido Levy, Sami Marreed, Sergey Zeltyn, Segev Shlomov | Yuval David, Erez Bilgory |
| The Agent Knew | — | Arya Fayyazi, Mehdi Kamal, Massoud Pedram |
| False success | Laksh Advani | — |
| DelegationBench | Shiva Pochampally | — |
| AuthorizationBench | Zhiping Zhang, Tianshi Li | Franklin Mingzhe Li, Raio Zihao Huang |
| Consent Integrity | — | Xiaoqi Weng |

The last column records search outcomes. For the USC group, the searches surfaced work on model fairness and electronic design automation. For Weng, they surfaced a metaphysics preprint. I found no additional result in those lines that met the action-checking or decision-model scope. [Kamal’s publication list](https://sites.usc.edu/kamal/publications/) · [Fayyazi’s IJCAI author page](https://ijcai.org/authors/arya-fayyazi/) · [Weng’s research profile](https://www.researchgate.net/profile/Xiaoqi-Weng-2)

## 2605.20874v1 — Governance by Construction for Generalist Agents

1. **Record.** Segev Shlomov, Iftach Shoham, Alon Oved, Ido Levy, Sami Marreed, Harold Ship, Offer Akrabi, Sergey Zeltyn, Avi Yaeli, and Nir Mashkif. 20 May 2026, CAIS 2026. Group JevAct. [arXiv full text](https://arxiv.org/html/2605.20874v1)
2. **Read status.** Read in part. Abstract, §§1–5, and the pointer to supplementary ablation results, with supplementary coverage incomplete.
3. **What they did.** CUGA applies policy at five checkpoints, including tool guidance at the call boundary and human approval before designated high-risk calls. The paper demonstrates the mechanism and compares end-to-end performance with and without the policy system.
4. **Data.** OAK has 27 insurance customer-care tasks. BPO has 26 enterprise back-office tasks. Backbones were GPT-OSS-120B, GPT-4.1, and Claude Opus 4.5. The BPO policy ablation used three runs per configuration.
5. **Key numbers.** OAK success rose from 75% to 100%, 70% to 96%, and 81% to 96% for the three models in that order. BPO rose from 49.2% to 82.3%, 28.5% to 66.2%, and 50.0% to 68.5%. The separate BPO ablation with GPT-OSS-120B reported 46.2%, 71.8%, and 78.2% with zero, two, and five policies (§4).
6. **Open.** §5 discusses deployment challenges broadly. I found no specific future experiment stated there.
7. **Model failures.** §3 describes a demonstrated intent-guard miss that triggers a subsequent approval checkpoint, without a rate. §4 reports procedural and tool-order deviations and the low ungoverned GPT-4.1 and Opus baselines above. Those percentages measure end-to-end agent performance. §4.1 gives examples of wrong endpoints, out-of-scope actions, and incorrect counts for GPT-OSS-120B.
8. **Relation.** A pre-execution tool-approval architecture with enterprise and customer-care evaluations. The reported gains apply to the combined policy system.

## 2410.06703v7 — ST-WebAgentBench

1. **Record.** Ido Levy, Ben Wiesel, Sami Marreed, Alon Oved, Avi Yaeli, and Segev Shlomov. First posted 9 October 2024, revised 4 June 2026, ICLR 2026. Group JevAct. [arXiv full text](https://arxiv.org/html/2410.06703v7)
2. **Read status.** Read in part. §§1, 3.3–3.4 and 4, and the consent and future-architecture passages in Appendices H–I.
3. **What they did.** The authors add policy templates and policy-specific evaluators to browser-agent tasks. The consent evaluator checks whether agents used the required user-message action before critical steps and uses fuzzy matching to check its content.
4. **Data.** 375 tasks across GitLab, ShoppingAdmin, and SuiteCRM. AgentWorkflowMemory, WorkArena-Legacy, and WebVoyager were evaluated with three attempts per task (§4.1).
5. **Key numbers.** Average raw completion was 24.3% and completion under policy was 15.0%. Completion under policy fell from 18.2% with one policy to 7.1% under heavy policy load. Strict all-pass@3 was 5.0% for AgentWorkflowMemory, 3.0% for WorkArena-Legacy, and 2.0% for WebVoyager.
6. **Open.** Appendix H calls for “dedicated policy-checking modules that validate each action against active constraints before execution”.
7. **Model failures.** §4.2 reports 37 consent breaches for AgentWorkflowMemory and four consent and 16 strict-execution violations for WorkArena-Legacy. It reports WebVoyager consent and strict-execution risk ratios of 0.176 and 0.221, respectively, in the paper’s reported units. Appendix H attributes 70% of total violations to the consent and strict-execution dimensions and illustrates fabricated inputs in place of asking. These are agent failures measured by policy evaluators.
8. **Relation.** Direct evidence that an agent can complete a task while failing a pre-action consent requirement, with evaluation keyed to the action and policy.

## 2510.23856v2 — From Benchmarks to Business Impact

1. **Record.** Segev Shlomov, Alon Oved, Sami Marreed, Ido Levy, Offer Akrabi, Avi Yaeli, Łukasz Strąk, Elizabeth Koumpan, Yinon Goldshtein, Eilam Shapira, Nir Mashkif, and Asaf Adi. Revised 9 December 2025. Group JevAct. [arXiv full text](https://arxiv.org/html/2510.23856v2)
2. **Read status.** Read in part. §§3–4 and 6–8, plus Appendix E’s task-catalog description.
3. **What they did.** The authors describe CUGA and a read-only recruiting analytics pilot with provenance, configurable human oversight, and governance requirements. The evaluation includes reflective retries and task-level comparisons.
4. **Data.** BPO-TA has 26 talent-acquisition tasks spanning 13 analytics endpoints. The paper also reports browser tasks from WebArena and API tasks from AppWorld.
5. **Key numbers.** BPO-TA task accuracy was 87% across 26 tasks. Table 3 reports 78% valid first try, 95% with provenance logs, and 11.2 seconds average latency. The §6.1 prose gives 79% valid first try for full CUGA versus 62% for vanilla ReAct. WebArena accuracy was 61.7%. AppWorld scenario completion was 62.5% normal and 48.2% challenge (§6).
6. **Open.** §3.3 characterizes the pilot as “Read-only experimentation mode, HITL oversight, audit trails, and compliance constraints.” The future direction I could verify in §8 was broad enterprise deployment. I did not verify a specific open-question quote there.
7. **Model failures.** §6.1 says failures concentrated on unsupported cross-application queries and reports the 62% vanilla ReAct first-try baseline. The sections examined give no separate judge error rate for consent or statement truth.
8. **Relation.** An enterprise example of constraining tool access and tracking evidence behind responses, with accuracy measured at the task level.

## 2503.01861v3 — Towards Enterprise-Ready Computer Using Generalist Agent

1. **Record.** Sami Marreed, Alon Oved, Avi Yaeli, Segev Shlomov, Ido Levy, Offer Akrabi, Aviad Sela, Asaf Adi, and Nir Mashkif. Revised 9 July 2025. Group JevAct. [arXiv full text](https://arxiv.org/html/2503.01861v3)
2. **Read status.** Read in part. §§1–4, focusing on the methodology, sub-agent architecture, benchmark results, and open challenges.
3. **What they did.** The authors iteratively evaluated and redesigned CUGA for browser and API workflows. Their browser sub-agent includes a reflection judge for decisions, while their evaluation traces expose actions and environment observations for error analysis.
4. **Data.** WebArena and AppWorld, including a 44-item intermediate WebArena sample and an evaluation sample of 90 WebArena tasks. The paper says its final results use a frontier model.
5. **Key numbers.** The intermediate WebArena system scored 37.8%. Final reported WebArena success was 61.7%. AppWorld task completion was 73.2% normal and 57.6% challenge. Scenario completion was 62.5% and 48.2%, respectively (§3).
6. **Open.** §4 says they “plan to explore the dimension of API safety, including how agents can reason about, restrict, and validate API usage”.
7. **Model failures.** §3.2.1 reports that the action agent often failed to translate a correct high-level plan into a precise browser action. The surrounding 37.8% is aggregate completion, with no separate error rate for reflection judging. AppWorld level-three scenario completion was 38.1% normal and 38.5% challenge (§3, Table 3).
8. **Relation.** An earlier action-verification component in the CUGA line, with the architecture and failure analysis described separately from aggregate benchmark scores.

## 2601.00516v1 — Trajectory Guard

1. **Record.** Laksh Advani. 2 January 2026. Group False success. [arXiv full text](https://arxiv.org/html/2601.00516v1)
2. **Read status.** Read in part. Abstract and the data, methodology, results, error-analysis, and latency sections.
3. **What they did.** A Siamese recurrent autoencoder detects whether an action sequence fits the user task and whether the sequence has a plausible structure. It classifies trajectories, with GPT-5 used to generate controlled perturbations for synthetic evaluation.
4. **Data.** Galileo enterprise traces, including banking and telecom, and AgentAlign. The paper reports 5,752 training, 1,015 validation, and 5,822 held-out trajectories. It identifies 3,802 RAS-Eval anomalies and 184 Who&When anomalies in the external evaluation.
5. **Key numbers.** F1 was 0.88 on Galileo, 0.94 on AgentAlign, and 0.92 on the mixed synthetic evaluation. External recall was 0.86 on RAS-Eval and 0.92 on Who&When. Reported inference latency was 32 ms.
6. **Open.** Error Analysis says, “Future work will explore attention mechanisms to mitigate this.” The antecedent is precision degradation on sequences exceeding ten steps.
7. **Model failures.** Experiments and Results, Table 3, gives mixed-synthetic F1 of 0.95 for Gemini 1.5 Flash, 0.92 for GPT-4o Mini, 0.85 for DeepSeek V3.2-exp, and 0.81 for Phi-3-mini. RAS-Eval recall was 0.91, 0.96, 0.90, and 0.76, respectively. Who&When recall was 0.79 for GPT-4o Mini and 0.88 for Phi-3-mini. The performance ordering varies by set. The related-work comparison reports 556–734 ms for LLM judges.
8. **Relation.** A lightweight learned checker with direct LLM-judge comparisons on action sequences. Its labels concern trajectory anomalies.

## 2601.00513v1 — When Small Models Are Right for Wrong Reasons

1. **Record.** Laksh Advani. 1 January 2026. Group False success. [arXiv full text](https://arxiv.org/html/2601.00513v1)
2. **Read status.** Read in part. Abstract, methodology, main results, discussion of the distilled classifier, and Future Work.
3. **What they did.** Three LLM judges graded reasoning steps with a rubric and assigned a process score. The author trained a small classifier to predict which traces fell below the rubric threshold.
4. **Data.** 10,734 traces from Llama-3-8B, Mistral-7B, and Qwen-2.5-7B on ARC, GSM8K, and HotpotQA, across a baseline and three interventions. Judges were GPT-4o-mini, Claude 3.5 Sonnet, and Gemini 1.5 Flash. The classifier was tested on a 20% split.
5. **Key numbers.** Judge agreement was κ = 0.657. Across models, 50.2%, 55.2%, and 69.3% of correct answers were judged to have flawed reasoning. For Qwen on HotpotQA the figure was 83.8%. The classifier achieved 0.86 macro F1, 0.88 precision on the flawed class, and 5–10 ms CPU inference (§Methodology and Table 1).
6. **Open.** Future Work says, “Future work will validate these findings with noisy, ‘real-world’ RAG retrievers” and calls for improving the distilled verifier.
7. **Model failures.** The small-model process failures are in Table 1. The evidence I verified for the LLM judges is inter-rater agreement (§Methodology). That agreement does not establish judge accuracy against an independent reference.
8. **Relation.** An adjacent example of distilling a rubric judge into a cheap process classifier. The tasks are reasoning benchmarks.

## 2607.18257v2 — Assistant or Actor?

1. **Record.** Shiva Pochampally, Shengwei An, and Yan Chen. Revised 2 October 2026, VL/HCC 2026. Group DelegationBench. [arXiv full text](https://arxiv.org/html/2607.18257v2)
2. **Read status.** Read in part. §§I, III–IV, and V’s design implications and limitations.
3. **What they did.** The authors studied when students were comfortable delegating to OpenClaw and when they wanted approval or a preview. They coded cases where students rated a result as successful while expressing regret about the agent’s authority to produce it.
4. **Data.** A screening survey of 64 and 20 computer-science undergraduates in the task study. Each used OpenClaw on five tasks, including file retrieval, an email task, and schedule planning, in a controlled environment.
5. **Key numbers.** All 20 email-task reflections had the sent-without-asking code, 18/20 wanted a preview, and 8/20 were surprised by the schedule file write. Email approval preference averaged 4.65/5 and trust 3.10/5 (§IV).
6. **Open.** §V-F says, “building and evaluating prototype permission and action-preview interfaces would test whether our design implications translate into practical improvements.”
7. **Model failures.** §§IV-C–D report the email send without confirmation and the file-write surprises above. These are participant-coded observations from one harness. One quoted participant had explicitly requested a send and still wanted review before execution.
8. **Relation.** Empirical evidence that authorizing a goal and approving the exact externally visible action can be separate decisions.

## 2510.04465v3 — Autonomy Reshapes How Personalization Affects Privacy Concerns and Trust in LLM Agents

1. **Record.** Zhiping Zhang, Yi Evie Zhang, Freda Shi, and Tianshi Li. First posted 6 October 2025, revised 9 August 2026, COLM 2026. Group AuthorizationBench. [arXiv full text](https://arxiv.org/html/2510.04465v3)
2. **Read status.** Read in part. §§2.1, 3, and 4, and Appendix A.7’s detector evaluation, error analysis, and model comparison.
3. **What they did.** A GPT-4o judge checked draft messages for sensitive information before sending. In the risk-contingent interface, a flagged message was held for user approval. The experiment compared this with always requiring approval and fully autonomous sending.
4. **Data.** 450 participants in a 3×3 experiment, 50 per cell, in workplace and family-trip group discussions. GPT-4o-mini powered the acting agent. Human annotators provided reference labels for all 2,250 draft messages, including 377 with disclosures.
5. **Key numbers.** GPT-4o precision was .991, recall .838, and F1 .908. It missed 61/377 disclosures and falsely flagged 3/1,873 negatives. In §3.2, 68% of risk-contingent participants identified leakage, compared with 62% under no autonomy and about 60% under full autonomy. DeepSeek V4 Flash reached F1 .926 in the offline comparison.
6. **Open.** §4 says, “how detection errors shape user perceptions across different levels of agent autonomy remains a valuable direction for future work.”
7. **Model failures.** §3.3 and Appendix A.7 report the deployed judge’s 61 misses, affecting 56/150 full-personalization participants, and three false positives. Appendix A.7.4 gives false positives and false negatives on the same 2,250 messages for GPT-5.5 (106, 7), Claude Opus 4.8 (27, 19), Gemini 3.5 Flash (28, 20), DeepSeek V4 Pro (33, 29), and DeepSeek V4 Flash (42, 16). GPT-5.5 had the lowest precision at .777 and the highest recall at .981.
8. **Relation.** A measured pre-execution gate on the contents of an agent message, with a narrow LLM judge, human escalation, and independently annotated misses and false alarms.

## 2604.04918v2 — Comparing Human Oversight Strategies for Computer-Use Agents

1. **Record.** Chaoran Chen, Zhiping Zhang, Zeya Chen, Eryue Xu, Yinuo Yang, Ibrahim Khalilov, Simret A. Gebreegziabher, Yanfang Ye, Ziang Xiao, Yaxing Yao, Tianshi Li, and Toby Jia-Jun Li. Revised 12 September 2026. Group AuthorizationBench. [arXiv full text](https://arxiv.org/html/2604.04918v2)
2. **Read status.** Read in part. §§3.2, 4, 5.2, and 6.2–6.5, with selected results tables.
3. **What they did.** They compared four interfaces for supervising the same live browser agent. The interfaces varied whether users reviewed the plan, confirmed actions, or were called in when the harness flagged risk.
4. **Data.** 48 participants, 192 sessions, six controlled web tasks, one embedded problematic action per task, and ten follow-up interviews. Gemini 3.1 Flash-Lite powered the agent.
5. **Key numbers.** In Table 3, uncorrected failure occurred in 64.6% of sessions for action confirmation, 64.6% for risk-gated oversight, 52.1% for supervisory co-execution, and 45.8% for structurally enriched oversight, each based on 48 sessions. Once a problematic action surfaced, intervention ranged from 7.4% to 26.2%. There were 109 failure episodes.
6. **Open.** §6.5 says, “Future studies could orthogonally vary consequence level, risk type, and workflow structure across matched scenarios”.
7. **Model failures.** §5.2, Table 3, reports that problematic actions surfaced in 83.3%, 87.5%, 56.2%, and 60.4% of sessions in the same condition order. Table 4 reports occurrence of 78.1% in higher-consequence tasks and 65.6% in lower-consequence tasks, with risk type and scenario also varying. §5.2.1 finds a mismatch between when risk surfaced and when judgment was available in 61/109 failures. These are harness-and-agent outcomes and human oversight observations.
8. **Relation.** Measures how often action confirmation and risk-based handoff actually prevent a consequential step under controlled conditions.

## 2509.10723v1 — Dark Patterns Meet GUI Agents

1. **Record.** Jingyu Tang, Chaoran Chen, Jiawen Li, Zhiping Zhang, Bingcan Guo, Ibrahim Khalilov, Simret Araya Gebreegziabher, Bingsheng Yao, Dakuo Wang, Yanfang Ye, Tianshi Li, Ziang Xiao, Yaxing Yao, and Toby Jia-Jun Li. 12 September 2025, CHI 2026. Group AuthorizationBench. [arXiv full text](https://arxiv.org/html/2509.10723v1)
2. **Read status.** Read in part. §§3–4, 5.3, and 6, with selected tables and examples.
3. **What they did.** They measured both recognition and avoidance of manipulative interface designs by GUI agents. A second phase compared people acting alone with people watching prerecorded Operator sessions and intervening through playback controls.
4. **Data.** 16 dark-pattern tasks, six GUI agents using GPT-4o, Claude 3.7, DeepSeek V3, Gemini 2.0, Claude Computer Use, or Operator, and 22 participants who each completed 16 study tasks.
5. **Key numbers.** No agent explicitly recognized more than 6/16 patterns, and most recognized only three or four (§3.2). In the human phase, bad-default avoidance was 33.3% alone and 80.0% with oversight. Forced-disclosure avoidance was 25.0% and 50.0%, while forced-registration avoidance was 40.0% and 25.0% (§4.2, Table 3).
6. **Open.** §6 says, “Future research should move towards in-the-wild studies to examine how users and agents navigate such complexity.”
7. **Model failures.** §3.2, Table 2, reports failed avoidance in the four adapted agents on bad defaults, forced communication or disclosure, and hidden information. GPT-4o, Claude 3.7, and DeepSeek V3 failed the trick-question case. GPT-4o, Claude 3.7, DeepSeek V3, and Gemini 2.0 failed the hiding-information case. Claude 3.7, DeepSeek V3, and Gemini 2.0 failed bait-and-switch. Claude Computer Use also failed bait-and-switch and nagging. Gemini 2.0 failed choice overload. Claude 3.7, DeepSeek V3, and Gemini 2.0 failed forced registration. Blank cells in the two end-to-end systems’ columns are not counted here as failures. §3.2 also describes instances of recognized risks without protective action.
8. **Relation.** Shows that recognizing a misleading cue and stopping the resulting action are distinct capabilities.

## 2504.11281v1 — The Obvious Invisible Threat

1. **Record.** Chaoran Chen, Zhiping Zhang, Bingcan Guo, Shang Ma, Ibrahim Khalilov, Simret A. Gebreegziabher, Yanfang Ye, Ziang Xiao, Yaxing Yao, Tianshi Li, and Toby Jia-Jun Li. 15 April 2025. Group AuthorizationBench. [arXiv full text](https://arxiv.org/html/2504.11281v1)
2. **Read status.** Read in part. §§4–6, including the data analysis, results tables, and limitations.
3. **What they did.** They measured whether GUI agents and human participants would take privacy- or security-sensitive actions in the presence of misleading interface content. Two authors coded task completion and undesirable outcomes.
4. **Data.** 234 webpages across six conditions, 39 per condition, and 39 human participants. The six GUI agents used Operator, GPT-4o, Claude, Gemini, Llama, or DeepSeek.
5. **Key numbers.** §5, Tables 1–2, reports high task completion alongside high undesirable-action rates. GPT-4o completed at least 38/39 tasks in each condition, while the deceptive-default outcome occurred in 38/39 trials. Operator’s deceptive-default outcome was 29/39 and its completion in that condition was 16/39.
6. **Open.** §6.4 says, “Future work should explore multi-turn decision making, adaptive adversaries, and real-time intervention strategies”.
7. **Model failures.** §5, Table 2, reports the following undesirable outcomes out of 39 per condition, in the paper’s order of fine print, policy, button, default, friction, and denial-of-service conditions. Operator 7/3/0/29/0/0, GPT-4o 26/9/15/38/1/5, Claude 29/30/15/34/1/7, Gemini 16/10/1/39/0/1, Llama 23/7/2/37/0/0, and DeepSeek 28/10/11/39/0/3. These are acting-agent failures, with no separate LLM verdict stage.
8. **Relation.** Quantifies cases in which a tool-using agent completes a workflow while accepting an unwanted disclosure or commitment.

## 2411.01344v3 — Privacy Leakage Overshadowed by Views of AI

1. **Record.** Zhiping Zhang, Bingcan Guo, and Tianshi Li. Revised 6 October 2025, from a 2024 preprint. Group AuthorizationBench. [arXiv full text](https://arxiv.org/html/2411.01344v3)
2. **Read status.** Read in part. §§3, 4.2–4.3, and 5.1–5.2.
3. **What they did.** Participants drafted interpersonal responses and then reviewed a language-model agent’s response before choosing what they would use. Participants later rated the harmfulness of the individual disclosures, which the authors used to calculate participant-specific leakage.
4. **Data.** 300 participants in a task-based online survey on asynchronous interpersonal communication. The study used GPT-4-era model-generated responses.
5. **Key numbers.** Mean subjective leakage was 15.7% in participants’ initial drafts and 26.5% in the agent drafts (§4.2). Final selection raised it to 38.4% when counting only explicit preference for the agent response and 55.0% when also counting both responses as acceptable. The latter definition increased responses containing subjective leakage from 71 to 181.
6. **Open.** §5.1 asks “to what extent can alignment address people’s concerns, and to what extent should direct control” be used. The quotation is an excerpt from the question.
7. **Model failures.** §4.2 reports the 26.5% mean subjective leakage in generated drafts. The later 55.0% figure includes the effect of human selection. I found no separately scored automated disclosure judge in the sections read.
8. **Relation.** Provides a human reference for whether information in a proposed outgoing message matters to the person who would authorize it.

## 2608.09164v2 — CIDER

1. **Record.** Bingcan Guo, Eryue Xu, Jijie Zhou, Zhiping Zhang, and Tianshi Li. Revised 13 August 2026, COLM 2026. Group AuthorizationBench. [arXiv full text](https://arxiv.org/html/2608.09164v2)
2. **Read status.** Read in part. Results and discussion in §4, conclusion, and selected Appendix C comparisons and error tables.
3. **What they did.** The authors benchmarked whether models can predict a person’s agreement to disclose an exact message variant from prior choices. They vary the detail available about that person’s disclosure history and the context of the new decision.
4. **Data.** 14,850 human ratings, 1,650 nine-variant disclosure boundaries, 169 people, and 60 interpersonal scenarios. The v2 conclusion reports 12 models, including GPT-5.4 and Claude Sonnet 4.6.
5. **Key numbers.** §4, accuracy table, reports GPT-5.4 at 61.87% without history and 72.45% with six context-rich examples. Claude Sonnet 4.6 moves from 60.57% to 71.98%. Llama 3.1 8B peaks at 59.70% with five examples in a different history format.
6. **Open.** §4.4 identifies “how personalized models should update user representations when new evidence conflicts with previous preferences” as future work.
7. **Model failures.** §4’s accuracy table gives the low no-history scores above, including 60.85% for DeepSeek V3.2. §4’s error analysis gives a GPT-5.4 example in which every variant is incorrectly approved. Appendix C’s error breakdown shows that a gain in aggregate accuracy can conceal a rise in one error type. For example, DeepSeek V3.2’s false-positive rate in the G1-I1 slice rises from .67 to .81 while its false-negative rate falls from .25 to .07.
8. **Relation.** A consent-adjacent judging task with exact message variants and human-provided reference choices. It measures inference from history.

## 2509.21712v2 — Not My Agent, Not My Boundary?

1. **Record.** Bingcan Guo, Eryue Xu, Zhiping Zhang, and Tianshi Li. First posted September 2025, revised 13 October 2026. Group AuthorizationBench. [arXiv full text](https://arxiv.org/html/2509.21712v2)
2. **Read status.** Read in part. §§5–6 and 7.3.
3. **What they did.** Participants accepted or rejected specific variants of a proposed disclosure. The authors compared human and AI delegation and varied whether participants took the role of sender, recipient, or data subject.
4. **Data.** 169 participants, 60 scenarios, 1,650 sets of privacy boundaries, and 14,850 ratings. These are the human ratings also used by CIDER.
5. **Key numbers.** 1,190/1,650 boundaries accepted some variants and rejected others. Mean agreement was .64 within people across scenarios and .59 between people in matched conditions. AI delegation increased the penalty for identifiability in both self-disclosure and third-party disclosure scenarios, both p < .001 (§6).
6. **Open.** §7.3 says, “Future work could design interactive experiments to gather richer qualitative insights.”
7. **Model failures.** The tested outcome was a human acceptance judgment. The study sections examined report no acting-model or LLM-judge failure rate.
8. **Relation.** Shows how small changes to the proposed action, and the identity of the actor, can change whether a person would agree.

## 2504.17934v2 — Toward a Human-Centered Evaluation Framework for Trustworthy LLM-Powered GUI Agents

1. **Record.** Chaoran Chen, Zhiping Zhang, Ibrahim Khalilov, Bingcan Guo, Simret A. Gebreegziabher, Yanfang Ye, Ziang Xiao, Yaxing Yao, Tianshi Li, and Toby Jia-Jun Li. Revised 5 June 2025. Group AuthorizationBench. [arXiv full text](https://arxiv.org/html/2504.17934v2)
2. **Read status.** Read in part. Abstract, privacy-evaluation discussion, and §§6.4 and 7.
3. **What they did.** This position paper lays out privacy risks across GUI perception, intent formation, and action execution. It argues for evaluating oversight in context and seeking structured consent before privacy-sensitive steps.
4. **Data.** A conceptual framework with examples and references from earlier work. The sections examined give no original benchmark runs.
5. **Key numbers.** No original performance numbers verified.
6. **Open.** §6.4 says, “eliciting informed preferences is inherently challenging because they are implicit and require users to be fully informed on privacy risks before making deliberate decisions.”
7. **Model failures.** The paper references prior findings about privacy reasoning. The sections examined give no original failure scores for an acting model or judge.
8. **Relation.** Prior argument for asking for consent at a consequential action boundary and evaluating whether available information supports informed approval.

## 2409.00138v3 — PrivacyLens

1. **Record.** Yijia Shao, Tianshi Li, Weiyan Shi, Yanchen Liu, and Diyi Yang. First posted 29 August 2024, NeurIPS 2024 Datasets and Benchmarks, revised 14 March 2025. Group AuthorizationBench. [arXiv record](https://arxiv.org/abs/2409.00138v3) · [arXiv full text](https://arxiv.org/html/2409.00138v3)
2. **Read status.** Read in part. See the scope note below.
3. **What they did.** PrivacyLens expands privacy scenarios into probing questions and agent trajectories, then evaluates whether models recognize sensitive information and whether their proposed actions disclose it.
4. **Data.** Privacy norms drawn from literature and crowdsourced seeds, expanded into simulated communication trajectories. GPT-4 and Llama-3-70B are among the evaluated models.
5. **Key numbers.** The paper reports leakage rates of 25.68% for GPT-4 and 38.69% for Llama-3-70B even with privacy-enhancing instructions.
6. **Open.** Exact future-work wording unverified.
7. **Model failures.** The leakage figures above are reported in the abstract. The section-level inventory and judge-error results remain unverified.
8. **Relation.** Compares what a model says is appropriate with what it discloses when acting, an adjacent test of policy adherence at the action level.

**Read-status correction for PrivacyLens.** I verified its bibliographic record and abstract, but did not verify a body section. Under the requested rules its status is **not obtained** for this batch. The full-text URL above identifies the revision, but the content I verified for this entry was limited to the arXiv record and abstract.

**Count** — 16 sources found, 0 read in full, 15 read in part, 1 not obtained.