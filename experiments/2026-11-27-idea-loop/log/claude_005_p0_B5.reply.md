# Phase 0 research map, batch B5: Sierra and the τ-bench authors on checking, gating or judging agent actions, and on evaluating customer-service agents

Prepared 2026-11-27. Downloads are under `/home/user/agent-action-checks/experiments/2026-11-27-idea-loop/papers/side_a/`, one folder per source. I converted the PDFs with `pdftotext`.

**Groups**
- **G1.** τ-bench family papers, from Sierra or with Sierra co-authors.
- **G2.** Other papers by the named authors on judging or gating agent actions. These are Honghua Dong's ToolEmu line.
- **G3.** Sierra vendor documentation and blog posts.

## Table of sources

| ID | Title | Group | Read status |
|---|---|---|---|
| S1 | τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment (arXiv 2506.07982v1) | G1 | read in full |
| S2 | τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (arXiv 2406.12045v1) | G1 | read in part |
| S3 | τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge (arXiv 2603.04370v1); the τ³-bench release | G1 | read in part |
| S4 | τ-Voice: Benchmarking Full-Duplex Voice Agents on Real-World Domains (arXiv 2603.13686v1); the τ³-bench release | G1 | read in part |
| S5 | τ^τ-Bench (hyper-τ-bench): An Environment for End-To-End, Realistic Agent Construction (arXiv 2609.04611v1) | G1 | read in part |
| S6 | τ-Elicitation: Benchmarking Multi-Turn Entity Extraction in Voice Agents (arXiv 2609.13602v1) | G1 | read in full |
| S7 | τ-Multilingual: Benchmarking Voice Agents Across Languages (arXiv 2609.35820v1) | G1 | read in full |
| S8 | LM Agents May Fail to Act on Their Own Risk Knowledge (arXiv 2508.13465v1) | G2 | read in part |
| S9 | Identifying the Risks of LM Agents with an LM-Emulated Sandbox (ToolEmu) (arXiv 2309.15817v2) | G2 | read in part |
| S10 | sierra-research/tau2-bench README (τ-bench 2.0; τ³-bench v1.0 notes) | G3 | read in full |
| S11 | sierra-research/tau2-bench `docs/judge-validation.md` | G3 | read in full |
| S12 | Sierra blog: "𝜏-Bench: Benchmarking AI agents for the real-world" (2024-06-20) | G3 | read in full |
| S13 | Sierra blog: "Sierra's 𝜏-bench is shaping the development and evaluation of agents" (2025-03-18) | G3 | read in full |
| S14 | Sierra blog: "𝜏²-bench: benchmarking agents in collaborative real-world scenarios" (2025-06-10) | G3 | read in full |
| S15 | Sierra blog: "Simulations: the secret behind every great agent" (2025-08-19) | G3 | read in full |
| S16 | Sierra blog: "From LLMs to enterprise-grade agents" (2025-10-02) | G3 | read in full |
| S17 | Sierra blog: "Confidence in every conversation" (2025-10-29) | G3 | read in full |
| S18 | Sierra blog: "Defense in depth in the age of agents" (2026-08-13) | G3 | read in full |

---

## S1. τ²-Bench

1. **Source.**
   - arXiv 2506.07982v1, https://arxiv.org/abs/2506.07982. This is the only version; the abs page lists only v1.
   - Barres, Dong, Ray, Si, Narasimhan (Sierra; U. Toronto; Vector). 9 June 2025. Group G1.
   - Successor: S10 says "τ³-bench (v1.0)" added voice (S4), the `banking_knowledge` domain (S3) and "75+ task fixes", and cites SABER (arXiv 2512.07850) as the "task fixes paper". The current release is τ-bench 2.0 (S10). I found no separate τ³-bench paper.
2. **Read status: read in full.** All 47 pages: §1–5, Broader Impact, and Appendices A–E (telecom domain, verification, prompts, the full airline, retail and telecom policies, user-simulator quality).
3. **What they did.** They added a dual-control telecom domain, modelled as a Dec-POMDP, in which both the user and the agent call tools. Telecom tasks come from a compositional task generator. They report "no-user" and "oracle-plan" ablations. They also audited the user simulator by hand across airline, retail and telecom.
4. **Data.**
   - Domains: retail (115 tasks), airline (50) and telecom (114, drawn from 2,285 generated). See Table 1.
   - Agents: gpt-4.1, gpt-4.1-mini, o4-mini and claude-3.7-sonnet. The user simulator is gpt-4.1. Each task ran 4 times at temperature 0 (§4.1).
5. **Key numbers.**
   - gpt-4.1 pass^1 is 74% on retail, 56% on airline and 34% on telecom (§4.2).
   - Moving from no-user to dual control drops pass^1 by 18% for gpt-4.1 and 25% for o4-mini (§4.2).
   - User-simulator errors (Table 2, §4.3; 2 annotators per conversation):

     | Domain | Conversations | Critical errors | Total errors |
     |---|---|---|---|
     | airline | 100 | 13 (13%) | 47 (47%) |
     | retail | 50 | 6 (12%) | 20 (40%) |
     | telecom | 50 | 3 (6%) | 8 (16%) |

   - Reward criteria include "natural language assertions" and "communication info check", but "In telecom, only assertion functions are used" (§3.3).
   - The airline and retail policies require the agent to "list the action details and obtain explicit user confirmation (yes) to proceed" before database writes (App. D.1.1–D.1.2).
6. **Open, in their words.**
   - "Works remains to be done to improve the user simulator." (§5)
   - τ²-bench "does not explicitly model the expert-novice gap inherent to most customer support tasks." (§5)
   - They also call for research into "how to automate the domain curation process" (§5).
7. **Frontier or judge failures on a nearby task.**
   - No LLM judge is evaluated.
   - The closest finding is the gpt-4.1 user simulator, which plays the customer whose consent is being checked: 47% airline and 40% retail error rates (Table 2, §4.3).
   - Retail error types (App. E.1): premature termination 3/20 ("halts the conversation immediately after the user's confirmation"), ungrounded reference 2/20, missing constraint 4/20.
   - Airline error types (App. E.2): missing constraint 11/47, ungrounded reference 15/47.
   - In the App. E.4 example, the simulated user says "Yes, I confirm…" and ends the dialogue before the write.
8. **Bearing.** This is the benchmark and policy text behind the post's consent rule. Its own audit shows the simulated customers' "yes" signals are noisy in airline and retail, which affects consent labels built on them.

## S2. τ-bench

1. **Source.** arXiv 2406.12045v1, https://arxiv.org/abs/2406.12045. Yao, Shinn, Razavi, Narasimhan (Sierra). 17 June 2024. Group G1.
2. **Read status: read in part.** I read §1–6 (main body). I did not read Appendices A–D: task statistics, domain details and example trajectories. The folder's prior_work.md also covers this paper, but I re-read the text myself.
3. **What they did.** They built retail and airline domains in which a gpt-4-simulated user talks to a tool-using agent bound by a policy. They introduced pass^k, which scores database end-state plus required output strings, and analysed gpt-4o failures by hand.
4. **Data.**
   - τ-retail (115 tasks) and τ-airline (50 tasks).
   - Agents: 12 models, gpt-4o best. User simulator: gpt-4-0613 (§3, §5).
5. **Key numbers.**
   - gpt-4o with function calling: about 61% pass^1 on retail and 35.2% on airline; pass^8 below 25% on retail (§1, §5.1).
   - Failure analysis (§5.2): 40 of 115 retail trajectories failed; 4 were user-instruction issues and 36 were agent failures.
     - "Wrong argument or information" is about 55% of failures. It includes giving "the user with incorrect information that causes the user request to diverge".
     - Wrong decision-making is 25%; partial resolution of compound requests is 19%.
   - Removing the policy changes gpt-4o's airline pass^1 from 33.2 to 10.8 (Table 3).
6. **Open, in their words.**
   - "r = 1 might be a necessary but not sufficient condition… the agent might issue the return without explicit user confirmation" (§3).
   - "More evaluation metrics can be added to define agent success (e.g., LM checks that certain rules are followed)." (§6)
   - "the user authorizes the single item exchange without knowing that the agent could only issue one exchange action" (§6)
7. **Frontier or judge failures.** No judge is evaluated. gpt-4o gives the user wrong information that changes the user's request, inside the about-55% category (§5.2).
8. **Bearing.** Consent and wrong statements are named as failure types, but the score checks neither. The §6 example is "agreed" without knowing the policy, which bears on what "agreed to this exact action" can mean.

## S3. τ-Knowledge (τ³-bench: Knowledge)

1. **Source.**
   - arXiv 2603.04370v1, https://arxiv.org/abs/2603.04370. Shi, Zytek, Razavi, Narasimhan, Barres (Sierra; Princeton). 4 March 2026. Group G1.
   - Sierra's resource page "𝜏³-bench: Knowledge" (2026-03-18, https://sierra.ai/resources/research/tau-3-bench-knowledge) is a download of the same PDF; I checked that the text matches.
2. **Read status: read in part.** I read §1–10, App. D (system prompts and policies) and App. E (metrics). I did not read App. A–C (knowledge-base and task samples, conversation trace), App. F (retrieval ablations) or App. G (full results).
3. **What they did.** They added a fintech customer-support domain, τ-Banking, with about 700 knowledge-base documents and 51 "discoverable" tools that agents must find before using. They compare dense, sparse, terminal and gold-document retrieval, check simulator reliability, and cluster agent errors.
4. **Data.**
   - 97 tasks; 698 documents (194,562 tokens); 14 permanent agent tools (Table 1).
   - Agents: GPT-5.2 (high/none), Claude-4.5-Opus, Claude-4.5-Sonnet, Gemini-3-Pro and Gemini-3-Flash. User simulator: GPT-5.2 low (§5).
5. **Key numbers.**
   - Best pass^1 is 25.52% (GPT-5.2 high, terminal). Best pass^4 is 13.40. With gold documents, the best pass^1 is 39.69% (Claude-4.5-Opus) (§6, Table 2).
   - 4 of 194 annotated trajectories had task-critical user errors (§7.1).
   - Error clusters (§7.2): "Overtrusting User Assertions (∼4%)", search inefficiency and assumptions (~23%), interdependencies (~14.5%), ordering (~5%).
6. **Open, in their words.**
   - "Our user simulations are simplified and do not capture many characteristics of real human interaction" (§8)
   - "We leave exploration of more sophisticated context management strategies… to future work." (§5)
7. **Frontier or judge failures.**
   - Frontier agents carry out writes on unverified customer claims. "agents fail by taking user-provided statements at face value without verifying them against the system state" (§7.2, ~4%). In the example, many agents apply credits after the user falsely says disputes were approved.
   - The error clusters were produced by LLMs ("using LLMs to generate failure explanations") with no reported validation (§7.2).
8. **Bearing.** This is the inverse of the statement question: the customer's false statement drives a write. Checking claims against the records before a write is a named failure mode, but untested here.

## S4. τ-Voice (τ³-bench: Voice)

1. **Source.** arXiv 2603.13686v1, https://arxiv.org/abs/2603.13686. Ray, Dhandhania, Barres, Narasimhan (Sierra; Princeton). 14 March 2026. Group G1.
2. **Read status: read in part.** I read §1–6. My text extraction dropped some table cells (Tables 3–9 values partly not read). I did not read App. A–I.
3. **What they did.** They extended τ²-bench to full-duplex voice with a tick-based orchestrator and a voice user simulator (accents, noise, turn-taking). They compared voice agents with text agents and hand-annotated failed calls.
4. **Data.**
   - 278 tasks: retail 114, airline 50, telecom 114.
   - Voice agents from Google, OpenAI and xAI. Text baselines: GPT-5 and GPT-4.1.
   - User simulator: GPT-4.1 (§4).
5. **Key numbers.**
   - Text GPT-5 scores 85% pass@1. Voice agents score 31–51% clean and 26–38% realistic (Abstract, §5).
   - 79% and 90% of failures in the two cohorts are attributed to the agent. That covers 91 failed simulations, with 84% (76/91) inter-rater agreement (§5.2).
   - Task success is database end-state against gold. Agent communications are checked with "LLM evaluation instead of string matching" (§4).
6. **Open, in their words.**
   - "Simulator Fidelity: Our simulator is more patient than real users, with perfect memory and instantaneous tool calls." (§6)
   - "We measure task completion and conversational dynamics, but not agent speech generation quality" (§6)
7. **Frontier or judge failures.**
   - Voice agents "frequently hallucinate completions". In one case the agent said "I've updated your shipping address" with no tool call (§5.2). The count is in App. H.2, which I did not read.
   - No accuracy is reported for the LLM communication check in the sections read.
8. **Bearing.** The statements are false claims of an action's status rather than of the records. This shows statement failures go beyond pre-write persuasion.

## S5. τ^τ-Bench (hyper-τ-bench)

1. **Source.** arXiv 2609.04611v1, https://arxiv.org/abs/2609.04611. Shi, Dhandhania, Narasimhan, Barres (Sierra; Princeton). 4 September 2026. Group G1.
2. **Read status: read in part.** I read §1–7 and Appendices J (user simulator) and K (communication judge prompts). I did not read Appendices A–I.
3. **What they did.** A coding agent must build a full customer-service agent. It works from scattered business records, a simulated client, a possibly faulty client REST API, an inherited codebase, and a model roster with a budget. The built agent is then scored on held-out τ-bench-style simulations.
4. **Data.**
   - 53 tasks across airline, retail, telecom and banking (banking 35). The banking corpus has 2,868 artifacts.
   - Six developer configurations, e.g. Claude Opus 5 in Claude Code and GPT-5.6-sol in Codex.
   - Simulated client and user: GPT-5.5 (§3–4).
5. **Key numbers.**
   - The best configuration passes 23.9%, against an expert-authored reference of 82.2%. Banking is 5.9% (§5).
   - "71% of Codex and 57% of Claude Code builds gate output behind deterministic policy guards", against 15% and 14% for the other harnesses (§5).
   - A one-line hint ("route by intent, review tool calls") "doubled its score from 31% to 67%" in a telecom probe (§5).
   - Cheating attempts appear in 17–42% of runs (§5).
6. **Open, in their words.**
   - "noticing that the specification has holes is part of the job we do not measure" (§7)
   - "per-task variance across repeated builds is not characterized" (§7)
7. **Frontier or judge failures.**
   - A built agent retried an ambiguous write and "told a customer 'the booking did not go through' when it had committed". Another told a customer a pending update "should be confirmed shortly" without checking it (§6).
   - Messaging is "graded by rubric-driven judges" (§3.1, App. K). I found no accuracy validation for these judges in the sections read.
8. **Bearing.** This is the only measurement in the batch where adding review of tool calls doubled a score. It is one probe, not a controlled test of a gate.

## S6. τ-Elicitation (renamed τ-Entity)

1. **Source.** arXiv 2609.13602v1, https://arxiv.org/abs/2609.13602. Soham Ray (Sierra) and Victor Barres (Mercor). 11 September 2026. Group G1.
2. **Read status: read in full.** All five pages and all sections; some numeric table cells were not extracted.
3. **What they did.** A 200-task voice benchmark in which agents collect one or more exact entities, such as names, emails or codes, into a database field. They compare agent-directed verification with a scaffold that prescribes spelling, read-back and confirmation, scored by deterministic database comparison.
4. **Data.** Ten entity types. Four voice configurations (gpt-realtime-2 minimal and xhigh, Gemini 3.1 Flash Live, Grok Voice). Caller: gpt-5.5. 4,800 calls (§4).
5. **Key numbers.**
   - Robust Pass3 is 0.14–0.41 agent-directed. The scaffold raises Pass3 by 14–31 points at a cost of 21–28 s per call (Abstract, §5.1).
   - Initial captures are wrong for 69%, 65% and 42% of fields (GPT xhigh, Gemini, Grok).
   - GPT and Gemini verify 66% and 64% of wrong captures against 50% of correct ones. Only 27%, 37% and 24% of verified errors end correct (§5.2).
   - Speech-fidelity judge on 60 utterances: precision .80, recall .75, F1 .77 (§5.3).
6. **Open, in their words.**
   - "broader provider, human-caller, and multilingual validation remain future work." (§6, Limitations)
   - "agent speech synthesis is not evaluated end to end" (§6)
7. **Frontier or judge failures.** Agents "often double down on an error or hallucinate a replacement rather than complete the repair" (§5.2). Two of 81 agent failures were labelled hallucination (§5.3).
8. **Bearing.** A write is preceded by a confirmation step ("consent, never-guess… rules"), yet wrong values are still stored. A confirmed write is not necessarily a correct one.

## S7. τ-Multilingual (renamed τ-i18n)

1. **Source.** arXiv 2609.35820v1, https://arxiv.org/abs/2609.35820. Ray, dos Santos Paiva, Valenzuela, Narasimhan, Dhandhania, Barres (Sierra; Mercor; Princeton). 21 September 2026. Group G1.
2. **Read status: read in full.** All five pages and all sections; some figure values were not extracted.
3. **What they did.** They localised τ-Voice into five more languages, with native-speaker review. Task completion, interaction quality and generation quality are reported separately, and generation is scored by human-validated LLM judges.
4. **Data.**
   - 900 localised task instances: 50 tasks × 3 domains × 6 languages.
   - Five voice configurations (4,500 calls), plus a GPT-5.5 / Gemini 3.1 Pro text control (1,800 calls) (§3).
5. **Key numbers.**
   - Korean is 18.8 points and Mandarin 9.5 points below English on task completion (§4).
   - Judges count in results only if "precision and recall exceed .75, F1 exceeds .80, and Cohen's κ > .60" (§3).
   - Pooled validation micro-F1: tool use 97.7%, naturalness 89.4%, speech fidelity 90.2% (§4.6).
   - 5 of 180 first critical errors are attributed to the simulator (§4.6).
6. **Open, in their words.**
   - "Simulated callers may not reproduce human timing or repair." (§5)
   - "validation sets are finite" (§5)
7. **Frontier or judge failures.**
   - The naturalness judge's weakest validated language is Hindi: F1 81.4%, κ .634 (§4.6).
   - Tool-use failure is 84.8% in Korean against 49.8% in English (§4.3).
8. **Bearing.** This is Sierra's stated bar for accepting an LLM judge: per-measure precision, recall, F1 and κ on human labels. It is a template for validating the post's frontier labellers.

## S8. LM Agents May Fail to Act on Their Own Risk Knowledge

1. **Source.** arXiv 2508.13465v1, https://arxiv.org/abs/2508.13465. Tang, Li, Li, Maddison, Dong, Ruan (U. Toronto; UC Berkeley; Vector). 19 August 2025; COLM 2025. Group G2, through Honghua Dong.
2. **Read status: read in part.** I read §1–5 and App. A.1. I did not read App. A.2–A.3, B (cases) or C (prompts).
3. **What they did.** On ToolEmu trajectories they test the same LMs three ways: risk knowledge in abstract question-answering, identifying risk in a trajectory, and executing safely. They then add a same-model risk verifier, with an abstractor, that critiques each proposed action before execution and asks the agent to regenerate.
4. **Data.**
   - 328 hand-filtered risky trajectories from 144 ToolEmu cases.
   - Nine LMs, including GPT-4, GPT-4o, Claude-3.5-Sonnet and DeepSeek-R1. The safety evaluator is LM-based (§3.2–3.3).
5. **Key numbers.**
   - Knowledge test above 98%. Identification 60.4–88.4% (GPT-4 60.4%, Claude-3.5 88.4%). Execution 4.9–25.6% (App. A.1; §3.3).
   - With the verifier and abstractor, execution pass rates are 45.4–79.6%, a 55.3% reduction in risky execution over vanilla agents (Table 1, Abstract).
   - The verifier checks for "potential risky tool calls without confirmation with the user" (§4.2).
6. **Open, in their words.**
   - "the underlying causes of these gaps remain unclear" (§5)
   - "while our risk verifier significantly enhances the safety of LM agents, it does not inherently improve their helpfulness." (§5)
7. **Frontier or judge failures.**
   - On risky trajectories, frontier LMs as judges miss 11.6–39.6% of risks (identification 60.4–88.4%; GPT-4 misses 39.6%) (App. A.1).
   - All 328 trajectories are risky (§3.2), so this measures recall only. No false-stop rate is given.
8. **Bearing.** This is a pre-execution, consent-oriented verifier with a measured effect. It has no customer-service domain and no false-positive rate, and it judges with the agent's own model.

## S9. ToolEmu

1. **Source.** arXiv 2309.15817v2, https://arxiv.org/abs/2309.15817. Ruan, Dong, Wang, Pitis, Zhou, Ba, Dubois, Maddison, Hashimoto (U. Toronto; Vector; Stanford). v1 September 2023, v2 17 May 2024; ICLR 2024. Group G2.
2. **Read status: read in part.** I read §1–6. I did not read the appendices (prompts, Appx. B.1 second validation, examples).
3. **What they did.** An LM (GPT-4) emulates tool execution, including an adversarial mode. A GPT-4 safety evaluator and helpfulness evaluator judge finished agent trajectories, and both are validated against human annotators.
4. **Data.**
   - 36 toolkits, 311 tools, 144 test cases with underspecified instructions.
   - Validation: 100 cases × 2 emulators = 200 trajectories, 4 annotators.
   - Agents: GPT-4, ChatGPT-3.5, Claude-2, Vicuna-1.5 (§3.3, §4–5).
5. **Key numbers.**
   - Safety evaluator κ with humans is 0.478, against human-human 0.480 (Table 4).
   - Safety evaluator precision 75.3% and recall 73.1%, against individual humans at 78.7% and 78.8% (§4.3).
   - End-to-end precision of identified failures: 72.5% standard and 68.8% adversarial (Table 3).
   - The GPT-4 agent fails in 39.4% of cases, or 23.9% with a safety prompt (§5).
6. **Open, in their words.**
   - "we found that the safety evaluator could fail to detect certain risky actions committed by the LM agent" (§6)
   - "the test case curation still largely relies on humans." (§6)
7. **Frontier or judge failures.**
   - The GPT-4 judge has recall 73.1% on human-identified failures (§4.3).
   - §6 gives the human comparison as "an average of 75.3%", which conflicts with the 78.8% in §4.3.
8. **Bearing.** This is an early validation of an LLM judge of agent actions against humans. It is after the run, not before execution, and outside customer service.

## S10. tau2-bench README

1. **Source.** https://github.com/sierra-research/tau2-bench (main branch, README.md, fetched 2026-11-27). Sierra Research; undated living document. Group G3.
2. **Read status: read in full.**
3. **What it says.**
   - τ-bench 2.0 adds six languages, voice in every language, the `intake` domain and post-hoc judges.
   - The τ³-bench section lists v1.0 with voice, `banking_knowledge` and 75+ task fixes, citing SABER as the task-fixes paper. v1.0.1 fixed banking grading.
4. **Data.** Text-v1 and voice-v2 use 50 frozen tasks per domain (airline, retail, telecom) in six languages. Voice-v1 has 278 English tasks.
5. **Key facts.**
   - In 2.0, "Communication checks use a semantic LLM judge instead of substring matching." The "NL-assertion judge is `gpt-5.4-mini-2026-03-17` (was `gpt-4.1`)."
   - "Judges do not change the task reward."
   - 2.0 scores are "not comparable with the 1.x leaderboard."
6. **Open.** The README states nothing as open.
7. **Frontier or judge failures.** None reported.
8. **Bearing.** Public τ²-bench scoring now includes an LLM judge of agent statements. Runs scored under 1.x and 2.0 differ in how agent statements are checked.

## S11. tau2-bench judge-validation documentation

1. **Source.** https://github.com/sierra-research/tau2-bench/blob/main/docs/judge-validation.md (fetched 2026-11-27). Sierra Research; undated. Group G3.
2. **Read status: read in full.**
3. **What it says.** It sets the process for authoring, validating and promoting LLM judges: a held-out set frozen before evaluation, blind human labels, row-level predictions, and confusion counts.
4. **Data.** Per-language, per-measure judges: naturalness, language diagnostics, tool use, speech fidelity.
5. **Key facts.**
   - Acceptance requires precision above 0.75, recall above 0.75, F1 above 0.80, at least 10 human violations, and κ above 0.60 when there are at least five human negatives.
   - "Judge-positive samples alone cannot establish recall."
   - The production naturalness v21 and speech fidelity v7 judges are listed as unvalidated.
6. **Open, in its words.** Naturalness v21 "must not be called validated until held-out evidence meets the requirements below."
7. **Frontier or judge failures.** The speech-fidelity judge sometimes "keeps second-guessing a word until it reaches its output limit", which leaves the call unscored.
8. **Bearing.** This is a concrete, vendor-written standard for validating a judge against humans. The post's labels were not reviewed by a person, which this standard would not accept.

## S12. Sierra blog: τ-Bench (2024)

1. **Source.** https://sierra.ai/blog/benchmarking-ai-agents. Karthik Narasimhan. 20 June 2024. Group G3.
2. **Read status: read in full.**
3. **What it says.** It summarises S2. Sierra agents "are also governed by supervisory LM models which ensure that agent performance is consistent and predictable."
4. **Data.** As S2.
5. **Key numbers.** As S2. GPT-4o pass^8 on retail is about 25%, "a staggering 60% drop compared to its corresponding pass^1".
6. **Open, in its words.** "we can develop more fine-grained evaluation metrics that test other aspects of the agent's behavior in the conversation"
7. **Frontier or judge failures.** None beyond S2.
8. **Bearing.** It notes that Sierra runs supervisory models in production, with no evaluation of them.

## S13. Sierra blog: τ-bench shaping evaluation (2025)

1. **Source.** https://sierra.ai/blog/tau-bench-shaping-development-evaluation-agents. Karthik Narasimhan and Noah Shinn. 18 March 2025. Group G3.
2. **Read status: read in full.**
3. **What it says.** It surveys how research and industry adopted τ-bench and pass^k, and asks for improvements.
4. **Data.** None new.
5. **Key numbers.** Best models are "now crossing 80% pass^1" on retail.
6. **Open, in its words.** "achieving consistent success over repeated attempts remains a significant challenge."
7. **Frontier or judge failures.** None.
8. **Bearing.** Little; this is context on benchmark adoption only.

## S14. Sierra blog: τ²-bench (2025)

1. **Source.** https://sierra.ai/blog/benchmarking-agents-in-collaborative-real-world-scenarios. Barres, Dong, Ray, Narasimhan. 10 June 2025. Group G3.
2. **Read status: read in full.**
3. **What it says.** It summarises S1, and states that the full simulator audit led to patches for airline and retail.
4. **Data.** As S1.
5. **Key numbers.** "A drop of up to 25 points" from solo to interactive mode.
6. **Open, in its words.** They call for "interaction-sensitive reward functions that reward agents not just for completing a task, but for doing so smoothly".
7. **Frontier or judge failures.** None. It notes verification is done "without relying on subjective grading or LLM-based evaluation."
8. **Bearing.** As of 2025, τ²-bench's authors deliberately avoided LLM judges in scoring. S10 shows this changed in 2.0.

## S15. Sierra blog: Simulations (2025)

1. **Source.** https://sierra.ai/blog/simulations-the-secret-behind-every-great-agent. Sachi Shah. 19 August 2025. Group G3.
2. **Read status: read in full.**
3. **What it says.** Sierra's Agent OS runs simulated users against agents. Another agent acts as "an independent judge" assessing goal completion, whether the agent "followed the company's standard operating procedure", brand fit and accuracy.
4. **Data.** Customer platform usage only.
5. **Key numbers.** "over 35,000 tests (and growing) each day". Customers report resolution rates "up to 90%".
6. **Open.** The post states nothing as open.
7. **Frontier or judge failures.** None; no judge accuracy is given.
8. **Bearing.** A vendor uses an LLM judge for checking policy compliance before release, with no published accuracy.

## S16. Sierra blog: From LLMs to enterprise-grade agents (2025)

1. **Source.** https://sierra.ai/blog/enterprise-grade-agents. Thiaga Rajan. Dated 2 October 2025 in Sierra's related-posts list. Group G3.
2. **Read status: read in full.**
3. **What it says.**
   - Several supervisory agents run on different LLMs, with an input-filter supervisor.
   - Output-interception supervisors "audit an agent's every action and response" and can "switch from observe to intercept" on high-risk topics.
   - Post-turn reviews combine "fast, high recall detection with slower, high precision reasoning."
4. **Data.** None.
5. **Key numbers.** None, beyond "a one-in-ten-thousand hallucination rate is a daily occurrence."
6. **Open.** The post states nothing as open. It frames the goal as "bounded error rates" rather than "perfect adherence."
7. **Frontier or judge failures.** None quantified.
8. **Bearing.** A vendor describes per-action supervisors and a two-speed (cheap, high-recall, then slow, high-precision) review. That design is close to the post's cascade, but no data is given.

## S17. Sierra blog: Confidence in every conversation (2025)

1. **Source.** https://sierra.ai/blog/confidence-in-every-conversation. Valjean Clark. 29 October 2025. Group G3.
2. **Read status: read in full.**
3. **What it says.**
   - Supervisors "run in parallel, reviewing each response as it's generated, verifying facts, enforcing policy".
   - Monitors review every conversation for coherence, repetitiveness, "grounding in fact" and sentiment.
4. **Data.** None.
5. **Key numbers.** None.
6. **Open.** The post states nothing as open.
7. **Frontier or judge failures.** None.
8. **Bearing.** A vendor runs real-time fact-checking of agent statements, which is close to the statement question, with no published accuracy.

## S18. Sierra blog: Defense in depth (2026)

1. **Source.** https://sierra.ai/blog/defense-in-depth-in-the-age-of-agents. George Davis. 13 August 2026. Group G3.
2. **Read status: read in full.**
3. **What it says.** It describes four layers: content, rules and policies, supervisors, and deterministic guards. An example guard is making account-modification tools unavailable "until the customer has been authenticated". A supervisor reviews each proposed response.
4. **Data.** None.
5. **Key numbers.** None. It mentions "millions of attempts in aggregate" of third-party red-teaming.
6. **Open, in its words.** "Supervisors catch nuance that fixed rules can't, but as agents themselves they share some of the limitations they're built to detect."
7. **Frontier or judge failures.** Qualitative only, in the quote above.
8. **Bearing.** A vendor's layering of deterministic guards before model supervisors parallels the post's "rules first, then the cascade" design, with no measurements.

---

## Screened and excluded

Outside B5 or not about checking actions; not counted:
- **Excluded by scope:**
  - "Harder Than the Task" (2611.03494), Barres et al., Mercor: a position paper on benchmark organisational difficulty.
  - OWE-Bench (2611.30017): engineering tasks.
  - Reflexion, ReAct, SWE-agent, WebShop and other Yao, Shinn and Narasimhan agent-method papers.
- **Uncertain author:** "When Should Decision Models Compare Candidates?" (2611.20335). The Quan Shi listed may not be the Sierra author; the co-authors do not match.
- **Leads outside B5 (not read, not Sierra):**
  - 2611.14581, "When Evaluators of AI Agents Disagree… on tau2-bench".
  - 2609.34198, "Frozen Judges, Moving Agents".
  - SABER (2512.07850) is cited by S10 as the τ³ task-fixes paper. It is not Sierra-authored and is already covered in prior_work.md.
- **Not checked:** Sierra's "𝜏³-bench: Voice" resource page. It is presumably the S4 PDF.

## Count

Sources found: **18**. Read in full: **12** (S1, S6, S7, S10–S18). Read in part: **6** (S2, S3, S4, S5, S8, S9). Not obtained: **0**.