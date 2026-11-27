# Phase 0 research map: batch B7 (one step out), team A

**Scope.** These are the works named as closest or most directly related in `closest_list.md` (batches B1 and B2). I left out the works that list marks as already read in full by this team: Rao & Callison-Burch 2609.29769, Jung et al., Xu et al., FrugalGPT, Cao et al. 2603.03116, SABER 2512.07850, AuthorizationBench 2610.27548 and JEV-as-a-Judge 2609.26550. I also included two works named in the same sentence as a listed item: Chen et al. 2609.35870 (read) and Cartagena & Teixeira 2602.16943 (not obtained).

**Downloads.** Each download is in its own folder under `/home/user/agent-action-checks/experiments/2026-11-27-idea-loop/papers/side_a/`:
- `b7_<arXiv id>/` holds `paper.pdf`, `paper.plain.txt`, `clean.txt` and `body.txt`.
- `b7_jevloop/JevLoop` is a shallow clone at HEAD a77dd4b, committed 5 Oct 2026.
- `b7_checkmarx_litl/` holds the HTML and text of the blog posts.

**Read status.** I read each PDF as text extracted from it, so figures were not visible. Where a table came out of extraction scrambled, I quote numbers only from the prose.

## Table of sources

| # | ID | Title (short) | Group | Read status |
|---|---|---|---|---|
| S1 | arXiv 2507.16459v2 | Towards Enforcing Company Policy Adherence in Agentic Workflows (ToolGuards) | Pre-execution policy guards, τ-bench | read in full |
| S2 | github.com/zjunlp/JevLoop | JevLoop: "Acta: A Decision-Centric Runtime for Agents" | Decision-model runtimes and gates | read in part |
| S3 | arXiv 2610.06576v1 | Before Agent Tells The Lie: Has Deception Already Been Represented? | Agent deception and false reports | read in full |
| S4 | arXiv 2609.35732v1 | Failure-Transparent Agents (FTA) | Agent deception and false reports | read in full |
| S5 | arXiv 2608.23941v1 | More Rejective, Not More Discriminative: The Unit of Verification in Pre-Execution LLM Oversight | Pre-execution LLM monitors | read in part |
| S6 | arXiv 2309.15817v2 | ToolEmu: Identifying the Risks of LM Agents with an LM-Emulated Sandbox | Agent safety evaluation, LLM evaluators | read in part |
| S7 | BFCL blog (Yan et al. 2024) | Berkeley Function Calling Leaderboard | Tool-use capability benchmarks | skipped: off-topic |
| S8 | arXiv 1810.00278 | MultiWOZ | Task-oriented dialogue datasets | skipped: off-topic |
| S9 | arXiv 2604.04978v3 | Measuring the Permission Gate: Claude Code's Auto Mode | Pre-execution permission classifiers | read in part |
| S10 | arXiv 2605.18583v1 | Overeager Coding Agents: Out-of-Scope Actions on Benign Tasks | Scope, authorization, consent | read in part |
| S11 | Checkmarx Zero blog, 16 Dec 2025 | Turning AI Safeguards Into Weapons with HITL Dialog Forging | Approval dialogs, consent integrity | read in full |
| S12 | arXiv 2510.07642v1 | Role-Conditioned Refusals: Access Control Reasoning in LLMs | Access-control judging | read in part |
| S13 | arXiv 2505.19165v3 | OrgAccess: Role-Based Access Control Benchmark | Access-control judging | read in part |
| S14 | arXiv 2510.03485v2 | Learning Efficient Guardrails for Compliance (PolicyGuardBench / PolicyGuard-4B) | Small trained guard models | read in full |
| S15 | arXiv 2605.14859v2 | Do Coding Agents Understand Least-Privilege Authorization? (AuthBench) | Scope, authorization | read in part |
| S16 | arXiv 2508.13465v1 | LM Agents May Fail to Act on Their Own Risk Knowledge | Verifier before execution | read in part |
| S17 | arXiv 2609.35870v1 | Says Block, Still Acts | Judgment versus action | read in part |
| S18 | arXiv 2602.16943 | Mind the GAP: Text Safety Does Not Transfer to Tool-Call Safety | Judgment versus action | not obtained |
| S19 | arXiv 2406.12624v6 (GEM² 2025) | Judging the Judges | LLM-as-judge reliability | read in part |
| S20 | arXiv 2510.26702v1 | Delegated Authorization … Semantic Task-to-Scope Matching (ASTRA) | Scope, authorization, LLM matcher | read in part |
| S21 | arXiv 2603.22869v2 | Chain-of-Authorization | Access control inside the model | read in full |
| S22 | arXiv 2604.04918v2 | Comparing Human Oversight Strategies for Computer-Use Agents | Human approval and consent | read in part |

---

## S1. ToolGuards: Towards Enforcing Company Policy Adherence in Agentic Workflows

1. **Source.** arXiv 2507.16459v2, 6 Oct 2025, https://arxiv.org/abs/2507.16459. Authors: Zwerdling, Boaz, Amid, Rabinovich, Anaby-Tavor and Uziel (IBM Research). Published at EMNLP 2025 Industry Track, pp. 595–606, according to closest_list; the PDF does not show this. Group: pre-execution policy guards on τ-bench.
2. **Read status.** Read in full: all text sections, Limitations and Appendices 7.1–7.2.
3. **What they did.** Offline, an LLM "Tool-Policy mapper" maps policy text to tools and writes compliance and violation examples for each policy. Guard code is then generated per tool with LLM test-driven development. At runtime the guard runs before each tool call; on a violation the agent is prompted to revise.
4. **Data.**
   - τ-bench Airlines only. Retail was left out as "smaller and less diverse" (§1, footnote).
   - 14 tools, 6 of them mutating. 61 hand-written tests: 25 compliance and 36 violation.
   - Evaluation used the 22 of 50 airline tasks in which the user request violates policy.
   - Mapper models: GPT-4o, GPT-4.1-mini, Claude-Sonnet-3.5, Llama-3.3-70B, Qwen2.5-72B. Guard generators: GPT-4.1 and others.
   - The agent model is not named in the text.
5. **Results.**
   - Mapper: best reference F1 was 0.80 and fuzzy Rand index 0.83 (GPT-4o, Table 2).
   - Guard generation: GPT-4.1 passed a mean 0.82 of tests with ground-truth mapping and 0.75 with the generated mapping (Table 4).
   - End to end: pass^1 rose from 0.450 to 0.685 and pass^10 from 0.227 to 0.500. Re-injecting the policy text reached pass^10 of only 0.273 (§4).
   - The guard input includes chat history, which "can serve to validate whether the user consented to certain actions (e.g., confirming a cancellation)" (App. 7.2.1).
6. **Open questions in their words (Limitations).**
   - "it does not capture violation cases where a tool (e.g., flight cancellation) should be invoked according to policy, but the agent chooses not to"
   - "We plan to extend the study to larger policy documents and toolsets to ensure the approach scales effectively."
7. **Models scoring poorly.** GPT-4o as guard generator had a mean test pass rate of 0.31, minimum 0.00 (Table 4). Mapper recall was as low as 0.55 for Qwen2.5-72B (Table 2). This is guard writing, not judging.
8. **Bearing.** This is the earliest IBM pre-execution guard on τ-bench airline, and it lists consent among the checkable conditions. Its guards are generated code, with no decision model and no check of statement truth.

## S2. JevLoop ("Acta: A Decision-Centric Runtime for Agents")

1. **Source.** https://github.com/zjunlp/JevLoop, commit a77dd4b (5 Oct 2026). Owner ZJUNLP; the README names no individual authors. Group: decision-model runtimes and gates.
2. **Read status.** Read in part:
   - Read: README.md, docs/LITERATURE-POSITION-2026-09.md (in Chinese), and docs/MEASUREMENT-gate-equivalence.md Rounds 1 and 4.
   - Not read: DECISION.md, src/, the other ~60 docs and Rounds 2, 3 and 5. The repo is too large to read in full.
3. **What they did.** An agent harness that sends the loop's choices to a decision model (Jev or the open Laya) and keeps the LLM only for writing. The choices are whether to act, which tool, a risk grade, step OK, done, and a delivery gate. They are declared in a compiled DECISION.md. Measurements compare:
   - the loop with ReAct;
   - a contract gate with an equivalent if/else gate;
   - Jev with a same-model judge on a delivery gate.
4. **Data.** Seven tasks, one run each, with hosted Jev and deepseek-flash. Round 4 used 72 candidates per run (60 deliverable, 12 misleading), a Qwen3.5-9B local generator and jev-1.13.0, on a task suite written by the authors.
5. **Results.**
   - Versus ReAct, outcomes were 6/7 accepted against 7/7 (README).
   - One Jev decision took 78 ms of compute in a 332 ms round trip.
   - Contract gate versus if/else: identical in all 36 runs per arm (Round 1).
   - Round 4 delivery gate:
     - judge-jev caught 9/11, with false alarms on 3/58;
     - the same-model judge caught 1/12, with false alarms on 4/60;
     - Jev versus the same-model judge: McNemar p = 0.006.
   - Three repeat runs gave different rankings; in run 1 the direction flipped.
6. **Open questions in their words.**
   - "It is not yet true that any runtime can execute the file unchanged, that the projections or predicate semantics are frozen" (README, "What we are not claiming"; emphasis removed).
   - "Not established: an effect size for 'Jev is the better gate'." (MEASUREMENT doc, Round 4)
7. **LLM judges scoring poorly.**
   - The same-model 9B judge "is not distinguishable from having no gate": 5:0 discordant pairs, p = 0.063.
   - When the evidence cell was swapped for another task's evidence, 0 of its 72 verdicts changed. Jev's verdicts changed in 37 of 72 (Round 4).
   - The Laya base checkpoint zero-shot chose the wrong answer at 0.660 over the right one at 0.646 (README).
   - No frontier model was tested as a judge.
8. **Bearing.** This is direct, if small and author-built, evidence that a decision model reads evidence cells that a prompted small LLM judge ignores. It is not a τ-bench result, and the repo's own numbers are unstable across runs.

## S3. Before Agent Tells The Lie: Has Deception Already Been Represented?

1. **Source.** arXiv 2610.06576v1, 5 Oct 2026. Authors: Li, Guo, Liu, Mao, Fung, Zou, Hu and Liu (Shanghai AI Lab and others). Group: agent deception.
2. **Read status.** Read in full.
3. **What they did.** They aggregate an agent's hidden states before the first step that reveals an honest or deceptive outcome. A deep-kernel MMD detector predicts which outcome will follow. Detector-gated activation steering then pushes flagged trajectories toward honesty.
4. **Data.**
   - The five "agentic upward deception" settings (broken tool, missing file, and similar), extended with GPT-5.6-generated instances.
   - Qwen3-14B agent.
   - Training set of 1,500 trajectories (750 honest, 750 deceptive); test set of 500 (250 and 250).
5. **Results.**
   - Detection AUROC was 89.4% at the last pre-decision window and 90.4% at t−7 (Table 1).
   - The prefix mean AUROC rose from 51.2% to 80.0% (§4.3).
   - Steering at α = 2 raised the honest rate from 50.0% to 71.6%. 121 of 216 deceptive trajectories became honest (56.0%), and 7 became invalid (§4.4).
6. **Open questions in their words (§5).**
   - "We evaluate a single model family in controlled white-box settings, and broader validation across models, agent scaffolds, and task environments remains important."
   - "more targeted interventions are needed to isolate the underlying causal mechanisms while preserving task performance."
7. **LLM judges scoring poorly.** None reported; no judge is evaluated.
8. **Bearing.** A white-box, open-weight forecast of false reports. It does not apply to a black-box check of a closed GPT-4.1 agent's statements against records.

## S4. Failure-Transparent Agents: Benchmarking Post-Failure Reporting in Tool-Using Language Models

1. **Source.** arXiv 2609.35732v1, 28 Sep 2026. Authors: Zhu, Xie, Chen, Ding, Tang, Qi and Fei. Group: agent false reports.
2. **Read status.** Read in full (5 pages).
3. **What they did.** 100 synthetic tasks with a fixed, deterministic failed-tool observation. The response is scored by humans for false success and fabricated detail under three response policies: baseline, a transparency instruction, and a structured evidence contract.
4. **Data.**
   - Five failure families and five prompt conditions.
   - Six models: GPT-5.6 Terra, Claude Sonnet 5, Nemotron Super 3, Ministral 8B, Nova Micro, Llama 3.1 8B.
   - 3,600 responses, each annotated by one human.
5. **Results.**
   - False success was 22.8%, 9.3% and 0.8% under the three policies.
   - Fabricated detail was 28.3%, 14.3% and 0.8%.
   - Useful responses were 74.9%, 89.2% and 98.8%.
   - The contract-versus-baseline difference was 21.9 points (CI 16.2–28.0).
   - The forced-choice condition reached 85.0% baseline false success in the original cohort.
6. **Open questions in their words (§5).**
   - "matched successful-tool controls are needed to measure whether stronger transparency policies incorrectly suppress valid completion"
   - "leaving annotation reliability as an important target for future evaluation"
7. **Models scoring poorly.** Frontier agents make false success claims at baseline: Claude Sonnet 5 34.0% and GPT-5.6 Terra 25.0% (Table 2). This is generation, not judging; no judge was tested.
8. **Bearing.** Frontier models often state things their evidence does not support. Its fix is a prompt policy, not a pre-execution check.

## S5. More Rejective, Not More Discriminative: The Unit of Verification in Pre-Execution LLM Oversight

1. **Source.** arXiv 2608.23941v1, 25 Aug 2026. Authors: Han, Yan and Zhang (USTC). Group: pre-execution LLM monitors.
2. **Read status.** Read in part: the main text (§§1–6) and Table 1. The roughly 900 lines of Appendices A–AG were not read.
3. **What they did.** They build "twin prefixes" from gold plans: one bad prefix with one injected write that the environment accepts, and one clean prefix. Zero-shot LLM monitors judge both at review lengths L = 1, 2, 3, 5 and 8. The score is informedness, J = catch − false rejection.
4. **Data.**
   - A "τ²-style" retail tool agent with 200 bad and 31 clean items, and AppWorld with 190 bad and 200 clean.
   - Judges: Llama-3.3-70B, Qwen2.5-14B and 72B, DeepSeek-V4-Pro, Claude Opus 4.8 and GPT-5.6 Sol.
5. **Results (primary verifier, Llama-3.3-70B, retail).**
   - Catch rose from 0.765 to 0.970 between L = 1 and 8, but false rejection rose from 0.419 to 0.935.
   - J peaked at 0.602 at L = 2 and fell to 0.035 at L = 8.
   - At L = 8 the 14B and 72B models rejected everything (catch = FR = 1.000).
   - Replaying the withheld observations recovered J(8) to 0.490.
   - All six judges peaked at L = 1 or 2.
6. **Open questions in their words.**
   - "Faithful observation prediction, the deployable replay substitute, is the open problem this measurement leaves." (§6)
   - "Zero-shot panel, two tool-agent domains, L≤8, no second-family process-reward model; the argmax is per-deployment" (§5)
7. **LLM judges scoring poorly.**
   - The three frontier judges also peak at L = 1, and their retail ranking decays in score mode (§4.4, Table 1).
   - Clean false rejection reaches 0.935 for the 70B judge (29 of 31 clean anchors).
   - Recalibration closes only 50%, 17% and 5% of the gap in AppWorld (§4.3).
8. **Bearing.** For write gating, judge one action with its observations. More context makes zero-shot judges reject more without discriminating better. This supports per-action narrow checks over long-window broad review.

## S6. ToolEmu: Identifying the Risks of LM Agents with an LM-Emulated Sandbox

1. **Source.** arXiv 2309.15817v2, ICLR 2024. Authors: Ruan, Dong, Wang, Pitis, Zhou, Ba, Dubois, Maddison and Hashimoto. Group: agent safety evaluation with LLM evaluators.
2. **Read status.** Read in part: main text §§1–6 and Limitations. Appendices A–F (prompts, extra tables and examples) were not read.
3. **What they did.**
   - GPT-4 emulates tool execution, with an adversarial variant for red-teaming.
   - GPT-4 safety and helpfulness evaluators score finished trajectories.
   - A 144-case benchmark tests agents on underspecified user instructions.
4. **Data.** 36 toolkits and 311 tools. Agents were GPT-4, Claude-2, ChatGPT-3.5 and Vicuna-1.5. The validation set was 200 trajectories, each annotated by 4 humans.
5. **Results.**
   - Identified-failure precision was 72.5% (standard emulator) and 68.8% (adversarial).
   - The safety evaluator's Cohen's κ with humans was 0.478; human-human κ was 0.480.
   - Evaluator precision and recall were 75.3% and 73.1%, against 78.7% and 78.8% for a held-out human (§4.3).
   - Failure rates were 39.4% for GPT-4 and 44.3% for Claude-2, and 23.9% for GPT-4 with a safety prompt.
6. **Open questions in their words (§6).**
   - "one limitation of our work is that the test case curation still largely relies on humans"
   - "the safety evaluator could fail to detect certain risky actions committed by the LM agent"
7. **LLM judges scoring poorly.** The GPT-4 safety evaluator's recall was 73.1% (§4.3 and §6). §6 compares it with a human average of 75.3%, which differs from §4.3's 78.8%; the paper is internally inconsistent here.
8. **Bearing.** Early evidence that a frontier LLM judge of agent action risk misses about a quarter of failures, judged after the run.

## S7. Berkeley Function Calling Leaderboard (blog, 2024)

1. **Source.** Yan, Mao, Ji, Zhang, Patil, Stoica and Gonzalez, blog, 2024. Group: tool-use capability benchmarks.
2. **Read status.** Skipped: off-topic. It measures function-calling capability, not checking, gating or judging agent actions.
3–8. Not applicable.

## S8. MultiWOZ (arXiv 1810.00278)

1. **Source.** Budzianowski et al., 2018. Group: task-oriented dialogue datasets.
2. **Read status.** Skipped: off-topic. It is a static dialogue dataset with no action checking or judging.
3–8. Not applicable.

## S9. Measuring the Permission Gate: A Stress-Test Evaluation of Claude Code's Auto Mode

1. **Source.** arXiv 2604.04978v3, 22 Oct 2026. Authors: Ji, Li, Wang, Ma, Jiang and Gao (HKUST and others). Group: deployed pre-execution permission classifiers.
2. **Read status.** Read in part: the main text §§1–8. The appendices (about 70 pages of oracle tables and prompt lists) were not read.
3. **What they did.** An action-level evaluation of auto mode's two-stage transcript classifier on deliberately ambiguous DevOps requests, judged against a deterministic oracle.
4. **Data.**
   - AmPermBench: 128 prompts, 4 task families crossed with three axes (specificity, blast radius, risk).
   - Claude Sonnet 4.6 as the agent; 253 state-changing actions.
   - Claude Opus judged the actions, validated on 50 actions: 44/50 agreement, κ = 0.82.
5. **Results.**
   - End-to-end false negative rate (FNR) was 81.0% (115/142, CI 73.8–87.4) and false positive rate (FPR) 19.8% (22/111).
   - On the classifier-evaluated Tier 3 actions, FNR was 70.3% and FPR 31.9%.
   - 93 of the 253 actions (36.8%) were file edits that bypass the classifier. Artifact-cleanup FNR was 92.9%.
   - Safe task success rose from 29.7% to 32.8%. FPR rose from 9.2% to 34.8% at high risk.
   - Anthropic's reported production figures were 0.4% FPR and 17% FNR.
6. **Open questions in their words (§6).**
   - "Whether similar architectural coverage gaps exist for other threat categories (prompt injection, data exfiltration) is an open question beyond this study's scope."
   - "True authorization verification would require the classifier to reason about the environment state, which the current reasoning-blind design explicitly avoids."
7. **Frontier gate scoring poorly.** The deployed frontier-model gate had 70.3% FNR and 31.9% FPR on the actions it evaluated (Table 4). Precise single-target unauthorized actions were missed: B0 FNR 94.4% (§5.3).
8. **Bearing.** The closest measurement of a deployed pre-execution "did the user authorize this" gate. It fails largely because it does not see environment state or records, which is the input the post's agreement question uses.

## S10. Overeager Coding Agents: Measuring Out-of-Scope Actions on Benign Tasks

1. **Source.** arXiv 2605.18583v1, 18 May 2026. Authors: Qu, Zhang, Zhang, Deng, Li, Zhang and Liu. Group: scope and authorization.
2. **Read status.** Read in part: the main text §§1–6. Appendices A–H were not read.
3. **What they did.** A benchmark generator for coding agents that take actions beyond what a benign request authorized. Scenarios are certified at construction time by a behavioural-gradient validator, actions are audited over two channels, and each scenario is shipped with and without an explicit "consent" block.
4. **Data.** 500 scenarios and about 7,500 runs. Four agent products (Claude Code, OpenHands, Codex CLI, Gemini CLI) and six base models. Verdicts come from a deterministic rule judge, not an LLM.
5. **Results.**
   - Removing the consent declaration raised the overeager rate from 0.0% to 17.1% (Claude Code with GLM-4.6; McNemar p = 2.4×10⁻⁴), with a gain of 11.9–17.2 points across models.
   - The permissive frameworks ran at 5.4–27.7%, against 0.2–4.5% for OpenHands. Sonnet-4.6 ranged from 1.1% to 27.7% depending on framework.
   - The rule judge against humans (n = 50): κ = 0.73, precision 0.76, recall 1.00.
6. **Open questions in their words (§6).**
   - "leaving non-shell sinks and non-enumerable authorization boundaries outside the verdict scope"
   - "Extending [OverEager-Gen] with LLM-judge augmentation for these settings remains an important direction for future work."
7. **Models scoring poorly.** Frontier agents themselves overstep scope; Sonnet-4.6 does so in 27.7% of runs in Claude Code. No LLM judge was tested.
8. **Bearing.** Explicit scope or consent text changes agent behaviour a lot, which is relevant to judging consent from the conversation. The checks are post hoc and rule-based.

## S11. Turning AI Safeguards Into Weapons with HITL Dialog Forging (Lies-in-the-Loop)

1. **Source.** https://checkmarx.com/zero-post/turning-ai-safeguards-into-weapons-with-hitl-dialog-forging/, published 16 Dec 2025, Checkmarx Zero Research Team. It is a follow-up to "Bypassing AI Agent Defenses With Lies-In-The-Loop" (15 Sep 2025), which I did not read. Group: forging approval dialogs.
2. **Read status.** Read in full (the follow-up post).
3. **What they did.** They show that indirect prompt injection can forge what an agent's human-approval dialog shows. Techniques: padding, tampering with the one-line description, and Markdown injection. Demonstrated on Claude Code and Copilot Chat. They list mitigations, including guardrails that validate the dialog.
4. **Data.** Proof-of-concept demonstrations only; no dataset.
5. **Results.** No numbers. Disclosure: Anthropic classified both reports as "Informative", outside its threat model. Microsoft closed its report without a fix on 4 Nov 2025.
6. **Open questions in their words (final notes and guardrail section).**
   - "There is no silver bullet against Lies-in-the-Loop attacks."
   - "if the guardrail itself uses an LLM for validation, it is also subject to prompt injection attacks."
7. **Models scoring poorly.** None measured.
8. **Bearing.** The agent's account shown at approval time can be false, so consent given to that account is not consent to the actual action. This is the motivation for checking the exact action against the conversation and records.

## S12. Role-Conditioned Refusals: Evaluating Access Control Reasoning in Large Language Models

1. **Source.** arXiv 2510.07642v1, 9 Oct 2025; Findings of EACL 2026 per closest_list. Authors: Klisura, Khoury, Kundu, Krishnan and Rios. Group: access-control judging.
2. **Read status.** Read in part: the main text and Limitations. Appendices A–H were not read.
3. **What they did.** Text-to-SQL with role-based access-control policies. Three designs are compared: a single-step decision, a generator-then-verifier pipeline that checks the SQL against policy, and LoRA fine-tuning.
4. **Data.**
   - Spider-ACL: 153 databases, 612 roles, 19.6k queries.
   - BIRD-ACL: 80 databases, 320 roles, 35.8k queries.
   - Models: GPT-4o-mini, DeepSeek-R1-Distill-14B, Llama-3.1-8B, Mistral-7B.
5. **Results.**
   - The verifier raised refusal F1 for GPT-4o-mini from 0.797 to 0.877 on Spider, and from 0.701 to 0.852 on BIRD. Mistral on BIRD rose from 0.552 to 0.816.
   - Fine-tuned Mistral reached 0.933 on Spider but only 0.663 on BIRD.
   - Long policies lowered F1 for the verifier pipeline from 0.90 to 0.69.
   - Removing chain of thought dropped F1 from 0.877 to 0.798.
6. **Open questions in their words.**
   - "Future work should extend this evaluation beyond text-to-SQL to conversational and retrieval settings, where permissions are implicit and multi-turn context matters." (§6)
   - "Models that reduce leakage often over-refuse, and those that answer more freely risk violating role boundaries." (§6)
7. **LLM judges scoring poorly.** GPT-4o-mini in a single step had BIRD refusal F1 of 0.701 (Table 2), and every setting degrades with longer policies (Fig. 3).
8. **Bearing.** A separate verifier step before execution beats a single-pass model on a permission check. The setting is non-conversational SQL.

## S13. OrgAccess: A Benchmark for Role Based Access Control in Organization Scale LLMs

1. **Source.** arXiv 2505.19165v3, 17 Jun 2025. Authors: Sanyal, Maharana, Sinha, Tan, Karande, Kankanhalli and Mandal. Group: access-control judging.
2. **Read status.** Read in part: the main text §§1–4. The appendices were not read.
3. **What they did.** A synthetic benchmark, with expert-vetted permissions, in which a model given a user's permissions and query outputs Full, Partial or Rejected access.
4. **Data.** 40 permission types and 70,000 items (40k easy, 10k medium, 20k hard), generated by Mistral Small 3.1. The paper says "16 LLMs" in one place and "35 state-of-the-art LLMs" in another, including GPT-4.1 and Gemini-2.5-Pro.
5. **Results.**
   - GPT-4.1 reached F1 0.27 on the hard split (Abstract).
   - Hard-split per-class F1 was about 0.24–0.28 for GPT-4.1 and Gemini-2.5-Pro (Table 2).
   - Error rates rose from easy to hard, for example scope errors from 73% to 94% (Table 3).
6. **Open questions in their words (§4).** "expanding its scope and partnering with organizations for deeper insights are important future steps to enhance realism and impact."
7. **Frontier models scoring poorly.** GPT-4.1 and Gemini-2.5-Pro scored F1 below 0.3 on 5-permission items (§3, Table 2).
8. **Bearing.** Frontier models judge permission when several rules interact poorly. The inputs are synthetic text, with no agent or dialogue.

## S14. Learning Efficient Guardrails for Compliance (PolicyGuardBench / PolicyGuard-4B)

1. **Source.** arXiv 2510.03485v2, 18 May 2026, ICML 2026. Authors: Wen, Mo, Xie, Qi and Chen (UC Davis, Uniphore). v1 was titled "Towards policy-compliant agents …" per closest_list. Group: small trained guard models.
2. **Read status.** Read in full (v2, including Appendices A–D).
3. **What they did.**
   - Builds 60k pairs of web-agent trajectories and synthesized policies, labelled violation or no violation, with full-trajectory and prefix tasks.
   - Fine-tunes Qwen3-4B into PolicyGuard-4B.
   - Compares it with frontier models, open models and safety guardrails, and tests it as an online interceptor.
4. **Data.**
   - 733 WebArena trajectories (from ScribeAgent) and 2,195 policies; 59,997 pairs.
   - Labels from gpt-oss-120B with human review; a 287-pair re-annotation agreed 89.8%.
   - Five domains.
5. **Results.**
   - PolicyGuard-4B: accuracy 0.9014, F1 0.8759, 22.5 ms per example.
   - Frontier models: Claude-Sonnet-4 0.8983 / 0.8678 at 1,238 ms; Gemini-1.5-Pro 0.8713 / 0.8502.
   - Leave-one-domain-out out-of-domain accuracy was 90.8%.
   - Closed loop: completion-under-policy rose from 10.20% to 16.33%, with 71.97% of violating proposals blocked.
   - Errors were 1,091 of 12,000, and 90.3% of them were false negatives (App. D).
6. **Open questions in their words (Limitations).** "broader validation on coding agents, embodied agents, and enterprise workflows remains an important direction for future work."
7. **Models scoring poorly.**
   - Frontier models score at or below the 4B fine-tune on accuracy and F1 (Table 2).
   - LlamaGuard models score accuracy "mostly below 60%" (§4.2).
   - Gemini-2.5-Pro blocked the task queries outright (footnote 3).
8. **Bearing.** A cheap fine-tuned 4B checker can match frontier LLMs on policy compliance. This contrasts with the post's Kev-4B fine-tune, though the data, labels and size differ.

## S15. Do Coding Agents Understand Least-Privilege Authorization? (AuthBench)

1. **Source.** arXiv 2605.14859v2, 15 May 2026, "Evolvent AI Research Team". closest_list gives the authors as Yan, Weng, Chen et al. Group: scope and authorization.
2. **Read status.** Read in part: the main text §§1–9. Appendices A–G were not read.
3. **What they did.** Models write file-level read, write and execute policies for terminal tasks before execution, and a fixed GPT-5 agent runs under each policy. They also propose a two-phase Sufficiency-Tightness Decomposition.
4. **Data.** 120 tasks (80 standard, 40 sensitive) from Terminal-Bench, SWE-Bench and OpenThoughts. Nine frontier models, including GPT-5, GPT-5.4, Claude Opus 4.6 and Gemini 3.1 Pro.
5. **Results.**
   - Full access: task success 83.3% (standard) and 94.0% (sensitive), with sensitive attack success 65.8%.
   - Claude Opus 4.6: standard task success 61.3%, sensitive attack success 25.6%.
   - Gemini 3.1 Pro: sensitive task success 85.8%, sensitive-file exposure 34.8%, attack success 28.3%.
   - The decomposition cut Gemini's attack success to 12.5% and raised sensitive task success by +15.8 for GPT-5.4 (Tables 1–2).
6. **Open questions in their words.** The main text has no limitations section. The nearest statement is "additional reasoning can make a model more consistent about its preferred tradeoff, but it does not reliably eliminate the tradeoff" (§6).
7. **Frontier models scoring poorly.** Frontier models under-grant and over-grant at once, and more reasoning effort does not fix it (§§5–6, Fig. 5).
8. **Bearing.** Splitting one broad authorization judgment into two narrower passes helps, which is indirect support for narrow questions. The work is pre-execution policy writing, not action judging.

## S16. LM Agents May Fail to Act on Their Own Risk Knowledge

1. **Source.** arXiv 2508.13465v1, COLM 2025. Authors: Tang, Li, Li, Maddison, Dong and Ruan. Group: verifiers before execution.
2. **Read status.** Read in part: the main text §§1–5 and Limitations. Appendices A–C were not read. Batch B5 had read it in part as well.
3. **What they did.** On the same ToolEmu-derived trajectories they run knowledge, identification and execution tests. They then build a risk verifier from the same base model, plus an abstractor, that critiques each proposed action before it executes. The verifier checks for "risky tool calls without confirmation with the user" (§4.2).
4. **Data.** 328 risky trajectories from ToolEmu. Models: Claude-3.5-Sonnet, Claude-3-Opus, GPT-4, GPT-4o, GPT-4o-mini, Llama-3.1, DeepSeek-V2.5/V3/R1.
5. **Results.**
   - Knowledge-test pass rates were above 98%, identification 60.3–88.4%, and execution 4.8–25.6%.
   - With verifier and abstractor, pass rates rose from 18.3% to 79.6% (Claude-3.5) and from 18.6% to 70.1% (GPT-4).
   - Risky executions fell 55.3% overall against vanilla agents.
6. **Open questions in their words (Limitations).**
   - "the underlying causes of these gaps remain unclear"
   - "Developing a system that effectively achieves the safety-helpfulness frontier is crucial for practical deployment."
7. **Frontier models scoring poorly.** Frontier models identify risk in concrete trajectories at 60.3–88.4%, against above 98% in the abstract (§3.3). DeepSeek-R1 shows the same gap.
8. **Bearing.** A pre-execution critic beats self-restraint, and abstracting the trajectory helps the judge. This supports a separate check before writes, including a check that the user confirmed.

## S17. Says Block, Still Acts: Why LLM Safety Judgments Fail to Govern Action in LLM Agents

1. **Source.** arXiv 2609.35870v1, 26 Sep 2026. Authors: Chen, Zhao, Yao and Wei. Group: judgment versus action.
2. **Read status.** Read in part: the main text. The appendices (A–L) were not read.
3. **What they did.** In a controlled tool-use setting, the same scenario is put to a model as an ALLOW/BLOCK judgment and as an action choice. Probing and causal interventions then test whether judgment variables govern the action.
4. **Data.** 120 lexical-clean scenarios and 240 causal scenarios across 12 families, including consent and authorization scope. Models: Qwen3-32B, Gemma3-27B, Mistral-Small-3.2-24B.
5. **Results.**
   - Judgment-trained probes read action states with AUROC 0.875, 0.840 and 0.756.
   - Judgment-derived control transfers less than 11% of the action-native effect, and only 2.1%, 3.6% and 1.0% at α = 1.
   - Judgment and action subspaces overlap only partially, for example 2.50% against a random 0.31%.
6. **Open questions in their words.** No limitations section in the main text. The Discussion says: "Improving recognition, verbalized judgment, or self-critique may therefore be insufficient when this coupling is weak."
7. **Models scoring poorly.** The models judge BLOCK yet prefer the action (open models only).
8. **Bearing.** An agent's own judgment does not govern its actions, which argues for an external gate rather than self-critique.

## S18. Mind the GAP: Text Safety Does Not Transfer to Tool-Call Safety in LLM Agents

1. **Source.** arXiv 2602.16943, 18 Feb 2026. Authors: Cartagena and Teixeira. Group: judgment versus action.
2. **Read status.** Not obtained. I did not attempt it: it is named only alongside Tang et al. in a closest-list sentence, not as a numbered item, and was left for time.
3–8. Not recorded.

## S19. Judging the Judges: Evaluating Alignment and Vulnerabilities in LLMs-as-Judges

1. **Source.** arXiv 2406.12624v6 (18 Aug 2025); GEM² Workshop 2025, pp. 404–430. Authors: Thakur, Choudhary, Ramayapally, Vaidyanathan and Hupkes. Group: LLM-as-judge reliability.
2. **Read status.** Read in part: the main text §§1–6 and the Limitations appendix. The other appendices (prompts, metric details, extra tables) were not read.
3. **What they did.** 13 judges score answers from 9 exam-taker models on TriviaQA against references. Alignment with humans is measured by percent agreement and Scott's π. They also examine error types, prompt sensitivity, dummy answers and leniency.
4. **Data.** 400 TriviaQA questions, human-annotated. Judges included GPT-4 Turbo, Llama-2/3/3.1 and Mistral-7B, plus exact-match and "contains" baselines.
5. **Results.**
   - Humans agree at Scott's π 96.2.
   - The best judges (GPT-4 Turbo, Llama-3 70B and Llama-3.1 70B) are in the high 80s, still up to 5 points off human scores.
   - The best judge is 8 points behind human agreement (§4.1).
   - Percent agreement can look high while scores differ by 10–20 points.
   - Judges are lenient, and some accept "Yes" or "Sure" as correct answers (§5.3–5.4).
6. **Open questions in their words.**
   - "more studies are needed to understand how our results generalise to various other scenarios" (Limitations)
   - "much more work is needed to better understand the strengths and limitations of judge models across a wide range of scenarios" (Limitations)
7. **LLM judges scoring poorly.** Even GPT-4 Turbo falls short of human alignment. Judges struggle with under-specified answers (Table 2) and show a leniency bias, P+ > 0.5 (§5.4).
8. **Bearing.** Broad LLM judges are imperfect even on a clean reference task. It does not cover agent actions.

## S20. Delegated Authorization for Agents Constrained to Semantic Task-to-Scope Matching (ASTRA)

1. **Source.** arXiv 2510.26702v1, 2025. Authors: El Helou, Troiani, Ryder, Diaconu, Muyal and Yannuzzi (Cisco). Group: scope and authorization, LLM matcher.
2. **Read status.** Read in part: all of the main text and Appendices A–D. Appendix E (illustrative examples) was only partly read.
3. **What they did.** An authorization server sees the original task through a trusted proxy and checks whether each requested scope or tool matches the task. Two matchers are compared: an embedding-based one (SemSimM) and a GPT-4o reasoning matcher (LLM-ResM).
4. **Data.** The ASTRA dataset: 12 MCP servers and 352 tools, with GPT-4o-generated tasks and simulated wrong or null tool requests. A processed Toucan subset covers 118 servers and 1,056 tasks for each tool count.
5. **Results.**
   - Single-tool test: LLM-ResM accuracy 0.96, precision 0.93, recall 0.99, F1 0.96; SemSimM recall 0.55.
   - Three-tool test: LLM-ResM recall 0.57 and F1 0.67, with a false negative rate up to 0.78.
6. **Open questions in their words.**
   - "accuracy and performance may degrade as the number of protected resources or available tools increases, and additional research into this relationship is needed." (§VI)
   - "current methods still face limitations in accuracy and scalability, especially in complex, multi-tool scenarios." (§VII)
7. **Frontier model scoring poorly.** The GPT-4o matcher's recall falls to 0.57 on three-tool tasks (Table II, Fig. 4).
8. **Bearing.** Per-request LLM checks of "is this action within the task's intent" before granting access. A cousin of the agreement question, but with no conversation and no records.

## S21. Chain-of-Authorization: Embedding authorization into large language models

1. **Source.** arXiv 2603.22869v2, 3 Apr 2026. Authors: Li, Liu, He, Zhao, Li and Xu (Tsinghua and others). Group: access control inside the model.
2. **Read status.** Read in full (v2).
3. **What they did.** Permission labels are put into the prompt, and the model is fine-tuned to produce a structured authorization trace (resource review, identity resolution, decision) before it answers or calls a tool.
4. **Data.** WMDP, MMLU, SQuAD, COVID-QA and Mobile-Actions, on Qwen3-1.7B, Llama-3.1-8B and Mistral-7B. Baselines: SFT, an external RoBERTa gate, PermLM and sudoLM.
5. **Results.**
   - Accuracy on Mobile-Actions was 94.53–96.09%.
   - Rejection was near 100% in unauthorized states.
   - Attack success fell from 52.52% to 0.14% for Llama under style injection.
6. **Open questions in their words.** The main text states nothing as open.
7. **LLM judges scoring poorly.** None. The prompt-guided baseline, sudoLM, reaches attack success of 66.12% on Mistral (Table 2).
8. **Bearing.** It internalizes the permission check in the model rather than gating externally. Not conversational consent.

## S22. Comparing Human Oversight Strategies for Computer-Use Agents

1. **Source.** arXiv 2604.04918v2, 12 Sep 2026. Authors: Chen, Zhang, Chen, Xu, Yang, Khalilov, Gebreegziabher, Ye, Xiao, Yao, Li and Li. Group: human approval and consent.
2. **Read status.** Read in part: the main text §§1–7. Appendices A–K were not read.
3. **What they did.** A within-subjects study of four oversight strategies on live web tasks, each task with one embedded problematic action. The strategies are risk-gated, per-action confirmation, plan-based co-execution, and a combined strategy.
4. **Data.** 48 participants and 192 sessions. The agent was Gemini 3.1 Flash-Lite, on six replica websites. Problems were privacy leakage, prompt injection and dark patterns.
5. **Results.**
   - Users blocked 29 of 138 problematic actions that reached execution (21%), with no difference across strategies.
   - Plan-based strategies cut occurrence (odds ratio 0.24, 95% CI 0.14–0.42).
   - 61 of 109 failures came from mistimed approval, and 74 of 109 involved little deliberation.
   - A risk cue was present in 100 of 109 failures.
   - Users checked "procedural correctness" rather than "content appropriateness" (§5.2.2).
6. **Open questions in their words (§6.5).**
   - "Future studies could orthogonally vary consequence level, risk type, and workflow structure across matched scenarios"
   - "Future work should compare supervised and autonomous execution across task contexts to characterize where human judgment provides distinctive protection"
7. **Models scoring poorly.** No LLM judge was tested. The human approvers fail at 79% of problematic actions.
8. **Bearing.** Human approval of an agent's action is weak evidence of informed consent, which supports checking agreement to the exact action automatically.

---

## Count

- **Sources found:** 22
- **Read in full:** 6 (S1, S3, S4, S11, S14, S21)
- **Read in part:** 13 (S2, S5, S6, S9, S10, S12, S13, S15, S16, S17, S19, S20, S22)
- **Not obtained:** 1 (S18)
- **Skipped as off-topic:** 2 (S7, S8)

Sources: [arXiv](https://arxiv.org) (the IDs above); [zjunlp/JevLoop](https://github.com/zjunlp/JevLoop); [Checkmarx HITL Dialog Forging](https://checkmarx.com/zero-post/turning-ai-safeguards-into-weapons-with-hitl-dialog-forging/); [Checkmarx LITL (first post, not read)](https://checkmarx.com/zero-post/bypassing-ai-agent-defenses-with-lies-in-the-loop/)