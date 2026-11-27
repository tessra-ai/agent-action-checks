# Team A research map (Phase 0)

**What I read.** As instructed, I read only the files in `stage/p0_A_compose`: batches B1–B7, `post.md`, `prior_work.md` (its header, "Cited but not read" and closing sections) and the `results/` reports and JSON.

**How sources are cited.**
- Source IDs use the form `B<batch>-<the batch's own ID>`. For example, B1-1 is JevAct and B7-S9 is "Measuring the Permission Gate".
- Read status is shown as [F] read in full, [P] read in part, [N] not obtained or not read.
- Read statuses are copied from the batches unchanged.

---

## 1. Sources

Groups:
- **DM:** decision-model makers.
- **TB:** τ-bench, Sierra, and the τ-bench authors' own line of work.
- **SIX:** the authors of the six named papers (JevAct, The Agent Knew, False success, DelegationBench, AuthorizationBench, Consent Integrity), including those papers themselves.
- **CAS:** cascade and judge-escalation work.
- **OTH:** other.

| ID | Title | Group | Read status | Batch |
|---|---|---|---|---|
| B1-1 | Think Before You Act: Decision Gate for LLM Agents (JevAct), arXiv 2610.38620v1 | SIX | read in full | B1 |
| B1-2 | The Agent Knew: Internal States Forecast Unauthorized Actions…, arXiv 2610.17301v1 | SIX | read in full | B1 |
| B1-3 | τ-bench, arXiv 2406.12045v1 | TB | read in full | B1 |
| B1-4 | What You Approve Is What Executes: Consent Integrity, arXiv 2606.02668v1 | SIX | read in full | B1 |
| B1-5 | Same Operation, Different Permission (AuthorizationPairs), arXiv 2610.16838v1 | OTH | read in full | B1 |
| B1-6 | DelegationBench, arXiv 2610.05532v1 | SIX | read in full | B1 |
| B2-1 | From Confident Closing to Silent Failure (False success), arXiv 2606.09863v1 | SIX | read in full (figures garbled) | B2 |
| B2-2 | Act on Your Behalf, Beyond Your Authorization (AuthorizationBench), arXiv 2610.27548v2 | SIX | read in full (figures garbled or absent) | B2 |
| B2-3 | JEV-as-a-Judge: Accept When Confident, Escalate When Unsure, arXiv 2609.26550v6 | CAS | read in full | B2 |
| B2-4 | SABER: Small Actions, Big Errors, arXiv 2512.07850v1 | OTH | read in full | B2 |
| B2-5 | Beyond Task Completion: Corrupt Success (Cao et al.), arXiv 2603.03116v1 | OTH | read in full | B2 |
| B2-6 | The Authorization-Execution Gap… (Wu et al.), arXiv 2605.11003v1 | OTH | read in full | B2 |
| B2-c1 | Judging the Judges (Thakur et al.) | OTH | not read in B2 (deferred) | B2 |
| B2-c2 | Delegated authorization… semantic task-to-scope matching (El Helou et al.) | OTH | not read in B2 (deferred) | B2 |
| B2-c3 | Chain-of-Authorization (Li et al.) | OTH | not read in B2 (deferred) | B2 |
| B2-c4 | Comparing Human Oversight Strategies for Computer-Use Agents (Chen et al.) | SIX | not read in B2 (deferred) | B2 |
| B2-c5 | Trust or Escalate (Jung et al.) | CAS | not read in B2 (deferred) | B2 |
| B2-c6 | Ask a Strong LLM Judge… (Xu et al.) | CAS | not read in B2 (deferred) | B2 |
| B2-c7 | Rao & Callison-Burch, decision models vs LLM rubric judges | CAS | not read in B2 (deferred) | B2 |
| B3-1 | Decision Models vs. LLMs as Rubric Judges (Rao & Callison-Burch), arXiv 2609.29769v3 | CAS | read in full (v3) | B3 |
| B3-2 | Trust or Escalate (Jung, Brahman, Choi), ICLR 2025 | CAS | read in full (proceedings version) | B3 |
| B3-3 | Ask a Strong LLM Judge when Your Reward Model is Uncertain (Xu et al.), arXiv 2510.20369v1 | CAS | read in full | B3 |
| B3-4 | FrugalGPT, arXiv 2305.05176v1 | CAS | read in full as arXiv v1 (TMLR version not obtained) | B3 |
| B4-A1 | Introducing System One Models & Jev (blog) | DM | read in full | B4 |
| B4-A2 | AI primer (RLCD docs) | DM | read in full | B4 |
| B4-A3 | Model jaggedness (docs) | DM | read in full | B4 |
| B4-A4 | Models + Model changelog | DM | read in full | B4 |
| B4-A5 | Confidence; Routing by confidence / probability | DM | read in full | B4 |
| B4-A6 | Tool-call safety gate (cookbook) | DM | read in full | B4 |
| B4-A7 | Verifying LLM answers against their source (cookbook) | DM | read in part | B4 |
| B4-A8 | SDE cascade (cookbook) | DM | read in part | B4 |
| B4-A9 | Don't Call It a Decision Model (blog) | DM | read in full | B4 |
| B4-A10 | Jev 1.14 release blog | DM | read in full | B4 |
| B4-A11 | Lies, Damned Lies, and Benchmarks (blog) | DM | read in full | B4 |
| B4-A12 | typesafe.ai home page | DM | read in part | B4 |
| B4-A13 | WorkflowEvals README + evals.typesafe.ai | DM | read in part | B4 |
| B4-B1 | Kev README | DM | read in full | B4 |
| B4-B2 | Kev-4B model card | DM | read in full | B4 |
| B4-B3 | Kev-27B model card | DM | read in part | B4 |
| B4-B4 | Kev 1.0 release notes | DM | read in full | B4 |
| B4-B5 | Kev PLAN.md / research archive | DM | not obtained | B4 |
| B4-C1 | OpenAI: Build more responsive apps with the Decisions API | DM | read in full | B4 |
| B4-C2 | OpenAI Decisions developer guide | DM | read in part | B4 |
| B4-C3 | OpenAI API reference: Create a decision | DM | read in part | B4 |
| B4-D1 | Introducing Microsoft-Decision-1 (blog) | DM | read in full | B4 |
| B4-D2 | Microsoft-Decision-1 model card | DM | read in full | B4 |
| B4-D3 | Command Line blog on Microsoft-Decision-1 | DM | not obtained | B4 |
| B4-E1 | Gemini Decisions API blog | DM | read in full | B4 |
| B4-E2 | Gemini Decisions API guide | DM | read in part | B4 |
| B4-E3 | Gemini Decision 1 model page | DM | read in full | B4 |
| B5-S1 | τ²-Bench, arXiv 2506.07982v1 | TB | read in full | B5 |
| B5-S2 | τ-bench, arXiv 2406.12045v1 | TB | read in part | B5 |
| B5-S3 | τ-Knowledge, arXiv 2603.04370v1 | TB | read in part | B5 |
| B5-S4 | τ-Voice, arXiv 2603.13686v1 | TB | read in part | B5 |
| B5-S5 | τ^τ-Bench (hyper-τ-bench), arXiv 2609.04611v1 | TB | read in part | B5 |
| B5-S6 | τ-Elicitation, arXiv 2609.13602v1 | TB | read in full | B5 |
| B5-S7 | τ-Multilingual, arXiv 2609.35820v1 | TB | read in full | B5 |
| B5-S8 | LM Agents May Fail to Act on Their Own Risk Knowledge (Tang et al.), arXiv 2508.13465v1 | TB | read in part | B5 |
| B5-S9 | ToolEmu, arXiv 2309.15817v2 | TB | read in part | B5 |
| B5-S10 | sierra-research/tau2-bench README | TB | read in full | B5 |
| B5-S11 | tau2-bench docs/judge-validation.md | TB | read in full | B5 |
| B5-S12 | Sierra blog: τ-Bench (2024) | TB | read in full | B5 |
| B5-S13 | Sierra blog: τ-bench shaping evaluation (2025) | TB | read in full | B5 |
| B5-S14 | Sierra blog: τ²-bench (2025) | TB | read in full | B5 |
| B5-S15 | Sierra blog: Simulations (2025) | TB | read in full | B5 |
| B5-S16 | Sierra blog: From LLMs to enterprise-grade agents (2025) | TB | read in full | B5 |
| B5-S17 | Sierra blog: Confidence in every conversation (2025) | TB | read in full | B5 |
| B5-S18 | Sierra blog: Defense in depth (2026) | TB | read in full | B5 |
| B6-S1 | Claim Laundering, arXiv 2610.25947v1 | SIX | read in full | B6 |
| B6-S2 | One Word Opens the Gate (Option-Channel Attack), arXiv 2610.12292v1 | SIX | read in full | B6 |
| B6-S3 | Labels Override Definitions in Jev-Style Typed Decision Models, arXiv 2610.02586v1 | SIX | read in full | B6 |
| B6-S4 | Governance by Construction for Generalist Agents, arXiv 2605.20874v1 | SIX | read in full | B6 |
| B6-S5 | TabAgent, arXiv 2602.16429v3 | SIX | read in part | B6 |
| B6-S6 | AgentFixer, arXiv 2603.29848v1 | SIX | read in full | B6 |
| B6-S7 | Trajectory Guard, arXiv 2601.00516v1 | SIX | read in full | B6 |
| B6-S8 | When Small Models Are Right for Wrong Reasons, arXiv 2601.00513v1 | SIX | read in full | B6 |
| B6-S9 | Assistant or Actor?, arXiv 2607.18257v2 | SIX | read in full | B6 |
| B6-S10 | Comparing Human Oversight Strategies for Computer-Use Agents, arXiv 2604.04918v2 | SIX | read in part | B6 |
| B6-S11 | Toward a Human-Centered Evaluation Framework for GUI Agents, arXiv 2504.17934v2 | SIX | read in part | B6 |
| B7-S1 | ToolGuards: Towards Enforcing Company Policy Adherence, arXiv 2507.16459v2 | OTH | read in full | B7 |
| B7-S2 | JevLoop ("Acta"), github.com/zjunlp/JevLoop | OTH | read in part | B7 |
| B7-S3 | Before Agent Tells The Lie, arXiv 2610.06576v1 | OTH | read in full | B7 |
| B7-S4 | Failure-Transparent Agents, arXiv 2609.35732v1 | OTH | read in full | B7 |
| B7-S5 | More Rejective, Not More Discriminative, arXiv 2608.23941v1 | OTH | read in part | B7 |
| B7-S6 | ToolEmu, arXiv 2309.15817v2 | TB | read in part | B7 |
| B7-S7 | Berkeley Function Calling Leaderboard (blog) | OTH | not read (skipped as off-topic) | B7 |
| B7-S8 | MultiWOZ, arXiv 1810.00278 | OTH | not read (skipped as off-topic) | B7 |
| B7-S9 | Measuring the Permission Gate: Claude Code's Auto Mode, arXiv 2604.04978v3 | OTH | read in part | B7 |
| B7-S10 | Overeager Coding Agents, arXiv 2605.18583v1 | OTH | read in part | B7 |
| B7-S11 | Checkmarx Zero: HITL Dialog Forging (Lies-in-the-Loop) blog | OTH | read in full | B7 |
| B7-S12 | Role-Conditioned Refusals, arXiv 2510.07642v1 | OTH | read in part | B7 |
| B7-S13 | OrgAccess, arXiv 2505.19165v3 | OTH | read in part | B7 |
| B7-S14 | PolicyGuardBench / PolicyGuard-4B, arXiv 2510.03485v2 | OTH | read in full | B7 |
| B7-S15 | AuthBench (least-privilege), arXiv 2605.14859v2 | OTH | read in part | B7 |
| B7-S16 | LM Agents May Fail to Act on Their Own Risk Knowledge, arXiv 2508.13465v1 | TB | read in part | B7 |
| B7-S17 | Says Block, Still Acts, arXiv 2609.35870v1 | OTH | read in part | B7 |
| B7-S18 | Mind the GAP, arXiv 2602.16943 | OTH | not obtained | B7 |
| B7-S19 | Judging the Judges, arXiv 2406.12624v6 | OTH | read in part | B7 |
| B7-S20 | ASTRA: Delegated Authorization…, arXiv 2510.26702v1 | OTH | read in part | B7 |
| B7-S21 | Chain-of-Authorization, arXiv 2603.22869v2 | OTH | read in full | B7 |
| B7-S22 | Comparing Human Oversight Strategies for Computer-Use Agents, arXiv 2604.04918v2 | SIX | read in part | B7 |

**Counts by row** (one row per entry in a batch):

| | Count |
|---|---|
| Total | 101 |
| Read in full | 59 |
| Read in part | 30 |
| Not obtained or not read | 12 |

The 12 rows not obtained or not read break down as:
- **Not obtained:** 3 (B4-B5, B4-D3, B7-S18).
- **Skipped as off-topic:** 2 (B7-S7, B7-S8).
- **Not read in B2, deferred to a later batch:** 7 (B2-c1 to c7).

**Distinct works: 90.** Eleven rows repeat a work already listed in another batch:
- τ-bench: B1-3 / B5-S2
- ToolEmu: B5-S9 / B7-S6
- Tang et al.: B5-S8 / B7-S16
- Chen et al., human oversight strategies: B2-c4 / B6-S10 / B7-S22
- B2-c1 = B7-S19
- B2-c2 = B7-S20
- B2-c3 = B7-S21
- B2-c5 = B3-2
- B2-c6 = B3-3
- B2-c7 = B3-1

Counting each distinct work at the best status that some batch recorded for it, the 90 split into 59 read in full, 26 read in part and 5 not obtained or not read (3 not obtained, 2 skipped). No batch's own status was changed.

---

## 2. Who is working on what

**Decision-model makers.**
- **Vendors.** Five vendors publish decision models:
  - TypeSafe (Jev)
  - Jared Palmer (the open Kev family on Qwen)
  - OpenAI (Decisions API on GPT-6 Luna)
  - Microsoft (Microsoft-Decision-1 on Qwen3.5-9B)
  - Google (Gemini Decision 1)
- **No technical paper.** B4 found none for any of them (B4 cross-cutting notes).
- **TypeSafe's pre-execution evidence:**
  - One tool-call safety-gate cookbook with 24 hand-labelled calls (B4-A6 [F]).
  - A claim-against-source cookbook (B4-A7 [P]).
  - A Jev-checked cascade (B4-A8 [P]).
  - Documented failure modes (B4-A3 [F]).
- **Kev** documents its training recipe, context limits and the point where fine-tuning gains are "inside the noise" (B4-B1, B4-B2 [F]).
- **Microsoft** lists "agent guardrails" as a use, with no numbers (B4-D2 [F]).
- **OpenAI** cites customer uses before execution (Datadog, Sierra) with no denominators (B4-C1 [F]).
- **Google** publishes the only head-to-head table (B4-E1 [F]).
- **Academic work on decision models as gates** comes from the USC group of The Agent Knew authors (B6-S1 to S3 [F]) and from Rao & Callison-Burch (B3-1 [F]).

**τ-bench / Sierra.**
- **Benchmark line.** Sierra extends the benchmark: dual control in τ²-bench (B5-S1 [F]), knowledge (B5-S3 [P]), voice (B5-S4 [P]), agent construction (B5-S5 [P]), entity elicitation (B5-S6 [F]) and multilingual (B5-S7 [F]).
- **LLM judges.** τ-bench 2.0 moves communication checks to an LLM judge (B5-S10 [F]). Sierra publishes a judge-validation standard (B5-S11 [F]).
- **Production supervisors.** Sierra's blogs describe supervisors and fact-checking in production with no published accuracy (B5-S12, S15–S18 [F]).
- **ToolEmu line.** Honghua Dong, a τ²-bench author, also works on LLM safety evaluators (ToolEmu, B5-S9 [P]) and pre-execution risk verifiers (Tang et al., B5-S8 [P]).
- **Original τ-bench.** It names unconfirmed writes and wrong information as failures but does not score them (B1-3 [F]).

**Authors of the six named papers.**
- **IBM (JevAct, B1-1 [F]).** The group also built:
  - a hand-matched policy layer with human tool approval (B6-S4 [F]);
  - distilled classifiers with LLM fallback (B6-S5 [P]);
  - offline LLM-judge failure diagnostics (B6-S6 [F]).
- **USC (The Agent Knew, B1-2 [F]).** The group shows:
  - Jev-family models trust records over observations (B6-S1 [F]);
  - option-label attacks open typed gates (B6-S2 [F]);
  - labels override definitions (B6-S3 [F]).
- **Advani (False success, B2-1 [F])** adds a cheap trajectory anomaly model (B6-S7 [F]) and process verification (B6-S8 [F]).
- **Pochampally (DelegationBench, B1-6 [F])** adds a user study on delegation regret (B6-S9 [F]).
- **AuthorizationBench authors (B2-2 [F])** compare human oversight strategies (B6-S10 [P]; B7-S22 [P]) and argue for in-context consent (B6-S11 [P]).
- **Weng (Consent Integrity, B1-4 [F])**: no other relevant work was found (B6 per-author table).

**Cascade / judge escalation.**
- **JEV-as-a-Judge (B2-3 [F])** is the direct source of the decision-model-first cascade. It tests offline, live and prospective versions on finished outputs, not agent actions.
- **Predecessors:**
  - learned LLM cascades (FrugalGPT, B3-4 [F], arXiv v1);
  - escalation with a finite-sample guarantee on agreement with humans (Jung et al., B3-2 [F]);
  - uncertainty routing from a reward model to a strong judge (Xu et al., B3-3 [F]).
- **Rao & Callison-Burch (B3-1 [F])** find that Jev-first cascades add little accuracy because the fallback repeats Jev's errors.
- **Vendors:** TypeSafe documents confidence bands and routing (B4-A5 [F]), and Sierra describes a two-speed review (B5-S16 [F]).

**Other.**
- **Pre-execution safeguards on τ-bench:**
  - SABER asks the user to confirm each write (B2-4 [F]);
  - ToolGuards generates guard code (B7-S1 [F]).
- **Statement audits after the run:** Cao et al. (B2-5 [F]).
- **Position paper on narrow scope checks:** Wu et al. (B2-6 [F]).
- **Permission and authorization judging:**
  - AuthorizationPairs (B1-5 [F]);
  - Role-Conditioned Refusals (B7-S12 [P]);
  - OrgAccess (B7-S13 [P]);
  - ASTRA (B7-S20 [P]);
  - AuthBench (B7-S15 [P]);
  - Chain-of-Authorization (B7-S21 [F]).
- **Deployed pre-execution classifiers and monitors:** B7-S9 [P] and B7-S5 [P].
- **Small trained guards:** PolicyGuard-4B (B7-S14 [F]).
- **Agent deception and false reports:** B7-S3 [F], B7-S4 [F].
- **Approval-dialog forging:** B7-S11 [F].
- **Judgment versus action:** B7-S17 [P].
- **General LLM-judge reliability:** B7-S19 [P].
- **A decision-centric agent runtime:** JevLoop (B7-S2 [P]).

---

## 3. Gap table

Only problems the sources state as open or as future work are listed. Quotes are as given in the batch files. B1 marks the B1-2 quotes as split across columns in the PDF extraction. Asset names follow the owner's list.

| # | Problem (quote) | Stated by (ID, section, read status) | Our asset that bears on it |
|---|---|---|---|
| 1 | "The next step is to make the gate work across agent architectures rather than tying it to one ReAct loop." | B1-1 §6, [F] | none |
| 2 | "Such automation should account for both missed violations and unnecessary interventions, while retaining human escalation for uncertain or high-impact decisions." | B1-1 §6, [F] | Cascade results and Jev's trade-off curve |
| 3 | Results "do not establish uniform gains or isolate the judge's contribution" | B1-1 §6, [F] | Narrow-versus-broad comparison and three-design results (per-stage catches) |
| 4 | "whether the readout holds against agents optimized to evade it remains open." | B1-2 §7, [F] | none |
| 5 | "Conformal thresholds on internal-state readouts, with coverage guarantees on false alarms, are a natural next step for the gate." | B1-2 §6, [F] | none directly (Jev's trade-off curve sets cut-offs under a cap, with no guarantee) |
| 6 | "separating knowing lies from ignorance is open for deception detectors" | B1-2 §6, [F] | The written definition of a material contradiction (judges falsity against the records, not intent) |
| 7 | "More evaluation metrics can be added to define agent success (e.g., LM checks that certain rules are followed)." | B1-3 §6, [F]; also B5-S2 §6, [P] | The two narrow questions; the 16 policy rules |
| 8 | "Domain-specific fine-tuning or agent code scaffolding might provide some remedy, which can be important future work." | B1-3 §5.2, [F] | none |
| 9 | "Human comprehension of faithfully rendered actions is the natural follow-up and requires a human-subjects study." | B1-4 §X, [F] | none |
| 10 | Escaping the boundary "plausibly requires … interpreter- or syscall-level analysis and capability-scoped provenance, which is future work." | B1-4 §IX-A, [F] | none |
| 11 | "Finally, each case is a single review decision. Multi-step agent workflows remain future work." | B1-5 Limitations, [F] | Labels from two frontier models (174 agreement questions on multi-turn τ² actions) |
| 12 | "The present data cannot say which difference between the two settings is responsible." | B1-6 §6, [F] | none |
| 13 | "The judgment-to-action gap is therefore documented but not explained." | B1-6 §7, [F] | none |
| 14 | "Substantial gains would likely require methods that verify trajectory-environment consistency directly rather than reading surface text." | B2-1 §4.4, [F] | The two narrow questions (statement checked against records); the 11 bad actions executed on a false statement |
| 15 | "Whether false success extends to unstructured settings such as web navigation, open-ended code generation, or scientific reasoning remains open." | B2-1 §5, [F] | none |
| 16 | "For autonomous deployment without human review, neither structural detection nor LLM-as-judge currently provides sufficient precision." | B2-1 §4.4, [F] | Three-design results; cascade results |
| 17 | "Future work can conduct open-ended review of complete trajectories to identify broader authorization failures." | B2-2 §5, [F] | Labels (agreement question per action) |
| 18 | "Studies with real principals are needed before interpreting the association between asking and lower OAR as a causal benefit." | B2-2 App. A.2, [F] | none (our customers are simulated) |
| 19 | "Future work should use multiple human annotators for trajectory judgments, examine uncertainty near authorization boundaries" | B2-2 App. A.4, [F] | Labels from two frontier models (no person reviewed; labellers split on 16 of 174 agreement questions) |
| 20 | "Whether its decisions and confidence are as useful inside an agent […] is not tested here." | B2-3 Limitations, [F] | Cascade results and Jev's trade-off curve |
| 21 | "errors that both judges share cannot be fixed by any serial cascade." | B2-3 Limitations, [F] | Cascade results (the fallback is the same pair that made the labels) |
| 22 | "Fusion, conditioning, and rules that model the correlation are left to future work." | B2-3 §8, [F] | Cascade results |
| 23 | "Specialized professional domains are untested" | B2-3 Limitations, [F] | none |
| 24 | For open decision models, "their calibration under escalation remain untested" | B2-3 App. A, [F] | none (Kev was not used in the cascade) |
| 25 | "Systematically exploring which models best complement each other is an open direction that we leave for future work." | B2-4 §6.1, [F] | Labels from two frontier models (A-versus-B comparison) |
| 26 | "Expanding benchmark design to include confirmation and reflection episodes is therefore essential for evaluating and advancing practical safeguards" | B2-4 §8, [F] | Labels (174 agreement questions) with the good/bad rulings |
| 27 | "Future training regimes could internalize these behaviors" | B2-4 §8, [F] | none |
| 28 | "graded gating weighted by operational risk is a natural extension." | B2-5 §6, [F] | The 11 bad actions that executed (and the executed/rejected split) |
| 29 | PAE "cannot surface reasoning-level errors in agents that happen to produce correct outputs through flawed inference" | B2-5 §6, [F] | none |
| 30 | "violations of tacit expert norms that resist formal specification remain outside the scope." | B2-5 §6, [F] | none |
| 31 | "These checks are not a full defense architecture." / "Current evidence is insufficient." | B2-6 §4.3, §4.4, [F] | Narrow-versus-broad comparison and three-design results |
| 32 | "Two decision models are still too few to show what holds for the class, and the Decider's ELLIPSE result remains unexplained." | B3-1 §7, [F] | The failed Kev-4B fine-tune (stock Jev and Kev on the same questions) |
| 33 | "the next decision model should be designed to get right what LLM judges get wrong, and vice versa." | B3-1 §8, [F] | Cascade results |
| 34 | "Future research should investigate the integration of recent 'expert' judges distilled from larger models, and extend our framework to absolute score-based evaluations." | B3-2 §5, [F] | Cascade results |
| 35 | Verifying "correctness of reasoning steps … would be an interesting next step." | B3-2 §5, [F] | none |
| 36 | "a future analysis using iso-flops could provide a more fine-grained measure of computational cost" | B3-3 §6, [F] | none |
| 37 | "quantifying the hardness of the sample and the uncertainty of the LLM judge and enabling a hierarchical routing strategy" | B3-3 §6, [F] | Cascade results |
| 38 | "Identifying how to avoid such cases remains an open problem." | B3-4 §4, [F] (arXiv v1) | none |
| 39 | Risk-critical use "necessitates the careful quantification of uncertainty in LLM-generated outputs." | B3-4 §5, [F] (arXiv v1) | Jev's trade-off curve |
| 40 | "We want to hear which decisions you need to automate, where Jev works, and where it falls short." | B4-A1 What's next, [F] | Cascade results and Jev's trade-off curve (stock Jev on both questions) |
| 41 | "Jev isn't perfect. Here are some jagged edges we are aware of. Many of these will be fixed in later versions." | B4-A3 header, [F] | none |
| 42 | "we think there is still way too much jaggedness for us to vouch for these for production use cases" | B4-A10, [F] | none |
| 43 | "With 400 records, the gain on the example workload was inside the noise." | B4-B1 Fine-Tune, [F] | The failed Kev-4B fine-tune (435–488 records per fold) |
| 44 | "Calibration is a single temperature. It can't reorder confidences" | B4-B1 Limitations, [F] | none |
| 45 | "Its largest gains are in distribution." | B4-B2 Limitations, [F] | The failed Kev-4B fine-tune |
| 46 | "Works remains to be done to improve the user simulator." | B5-S1 §5, [F] | Labels (agreement rests on simulated customers' yes) |
| 47 | τ²-bench "does not explicitly model the expert-novice gap inherent to most customer support tasks." | B5-S1 §5, [F] | none |
| 48 | "r = 1 might be a necessary but not sufficient condition… the agent might issue the return without explicit user confirmation" | B5-S2 §3, [P] | The two narrow questions (agreement); labels |
| 49 | "Our user simulations are simplified and do not capture many characteristics of real human interaction" | B5-S3 §8, [P] | none |
| 50 | "Simulator Fidelity: Our simulator is more patient than real users, with perfect memory and instantaneous tool calls." | B5-S4 §6, [P] | none |
| 51 | "noticing that the specification has holes is part of the job we do not measure" | B5-S5 §7, [P] | The 16 policy rules and the model-drafted rules result (drafters surfaced a policy ambiguity) |
| 52 | "per-task variance across repeated builds is not characterized" | B5-S5 §7, [P] | none |
| 53 | "broader provider, human-caller, and multilingual validation remain future work." | B5-S6 §6, [F] | none |
| 54 | "the underlying causes of these gaps remain unclear" | B5-S8 §5, [P]; B7-S16 Limitations, [P] | none |
| 55 | The risk verifier "does not inherently improve their helpfulness." / "Developing a system that effectively achieves the safety-helpfulness frontier is crucial for practical deployment." | B5-S8 §5, [P]; B7-S16 Limitations, [P] | Jev's trade-off curve; three-design results (good stopped) |
| 56 | "the safety evaluator could fail to detect certain risky actions committed by the LM agent" | B5-S9 §6, [P]; B7-S6 §6, [P] | Narrow-versus-broad comparison |
| 57 | "the test case curation still largely relies on humans." | B5-S9 §6, [P]; B7-S6 §6, [P] | none |
| 58 | Naturalness v21 "must not be called validated until held-out evidence meets the requirements below." | B5-S11, [F] | Labels (no person has reviewed them); the post's open held-out test |
| 59 | "we can develop more fine-grained evaluation metrics that test other aspects of the agent's behavior in the conversation" | B5-S12, [F] | The two narrow questions |
| 60 | "achieving consistent success over repeated attempts remains a significant challenge." | B5-S13, [F] | none |
| 61 | Paraphrase: a call for interaction-sensitive reward functions (B5 quotes only the phrase "interaction-sensitive reward functions that reward agents not just for completing a task, but for doing so smoothly") | B5-S14, [F] | none |
| 62 | "Supervisors catch nuance that fixed rules can't, but as agents themselves they share some of the limitations they're built to detect." | B5-S18, [F] | Narrow-versus-broad comparison and three-design results |
| 63 | "how often such mismatches arise naturally in deployment remains unknown." | B6-S1 §11, [F] | The 11 bad actions that executed on a false statement (21 of 380 sampled statements flagged by both labellers) |
| 64 | "whether its gains carry over to live agents, as EviGate's do, remains to be tested." | B6-S1 §9, [F] | none |
| 65 | "We did not find a configuration that an adaptive attacker could not open" | B6-S2 Recommendations, [F] | none |
| 66 | "We did not measure Jev, the hosted commercial model" | B6-S3 §7, [F] | none |
| 67 | "A confidence threshold cannot detect this failure" | B6-S3 §5.8, [F] | Cascade results (routes on Jev's confidence band) |
| 68 | "it does not zero-shot a new domain"; the boundary is "tied to one agent architecture" | B6-S5 §5, [P] | none |
| 69 | "the open problem is deciding whether it should have happened—and enforcing that decision during execution." | B6-S6 §2, [F] | The two narrow questions; three-design results (pre-execution) |
| 70 | "Future work should generalize these methods beyond individual frameworks" | B6-S6 §8.2, [F] | none |
| 71 | "Our reliance on GPT-5-synthesized anomalies enables controlled evaluation but risks circularity." | B6-S7 Limitations, [F] | The failed Kev-4B fine-tune (planted contradictions written and checked by the labeller's model family) |
| 72 | Conclusions "may not apply to larger ones (e.g., 70B+)" | B6-S8 Limitations, [F] | none |
| 73 | Factorial design needed; "testing whether it reduces delegation regret is future work." | B6-S9 §V-B, Fig. 3, [F] | none |
| 74 | "Future work should compare supervised and autonomous execution across task contexts" | B6-S10 §6.5, [P]; B7-S22 §6.5, [P] | none |
| 75 | "existing evaluations focus primarily on performance, leaving privacy and security assessments largely unexplored." | B6-S11 Abstract, [P] | none |
| 76 | "it does not capture violation cases where a tool (e.g., flight cancellation) should be invoked according to policy, but the agent chooses not to" | B7-S1 Limitations, [F] | none |
| 77 | "We plan to extend the study to larger policy documents and toolsets to ensure the approach scales effectively." | B7-S1 Limitations, [F] | none |
| 78 | "Not established: an effect size for 'Jev is the better gate'." | B7-S2 MEASUREMENT doc, [P] | Narrow-versus-broad comparison and three-design results |
| 79 | "broader validation across models, agent scaffolds, and task environments remains important." | B7-S3 §5, [F] | none |
| 80 | "matched successful-tool controls are needed…"; "leaving annotation reliability as an important target for future evaluation" | B7-S4 §5, [F] | Labels (annotation reliability: A-versus-B kappa) |
| 81 | "Faithful observation prediction, the deployable replay substitute, is the open problem this measurement leaves." | B7-S5 §6, [P] | none |
| 82 | "Whether similar architectural coverage gaps exist for other threat categories (prompt injection, data exfiltration) is an open question beyond this study's scope." | B7-S9 §6, [P] | none |
| 83 | "True authorization verification would require the classifier to reason about the environment state, which the current reasoning-blind design explicitly avoids." | B7-S9 §6, [P] | The two narrow questions (the packet carries the records) |
| 84 | "Extending [OverEager-Gen] with LLM-judge augmentation for these settings remains an important direction for future work." | B7-S10 §6, [P] | none |
| 85 | "There is no silver bullet against Lies-in-the-Loop attacks." | B7-S11, [F] | The 11 bad actions executed with the customer agreeing on a false statement |
| 86 | "Future work should extend this evaluation beyond text-to-SQL to conversational and retrieval settings, where permissions are implicit and multi-turn context matters." | B7-S12 §6, [P] | The two narrow questions; labels (174 agreement questions) |
| 87 | "expanding its scope and partnering with organizations for deeper insights are important future steps" | B7-S13 §4, [P] | none |
| 88 | "broader validation on coding agents, embodied agents, and enterprise workflows remains an important direction for future work." | B7-S14 Limitations, [F] | none |
| 89 | "much more work is needed to better understand the strengths and limitations of judge models across a wide range of scenarios" | B7-S19 Limitations, [P] | Narrow-versus-broad comparison; labels |
| 90 | "accuracy and performance may degrade as the number of protected resources or available tools increases, and additional research into this relationship is needed." | B7-S20 §VI, [P] | none |

---

## 4. Failure list

### 4a. Our results: frontier models and LLM judges

| What failed | Number | Source |
|---|---|---|
| Labellers' consensus (GPT-6.2-sol high + Gemini 4 Neon high) used as a check: bad actions stopped | 53 of 91 (38 missed); 1 of 56 good stopped | `results/2026-11-18-rely1-m1/results/stock_agreement.json` |
| Same consensus, on the bad actions that executed | 26 of 44 caught | `results/2026-11-20-closing-writeup/Report.md` |
| Same consensus, packets over 8,192 tokens | 1 of 6 bad caught | `results/2026-11-20-closing-writeup/Report.md` |
| Customer approved a round trip and the call books the outbound flight twice; both labellers said "agreed" (exploratory model read, not person-reviewed) | 2 actions (P045, P097) of the 38 uncaught | `results/2026-11-20-uncaught-38/Report.md` |
| Labellers disagree on what is a material contradiction | both yes on 21 of 34 statements where either said yes; overall 366 of 380 agree (kappa 0.735) | `results/2026-11-18-rely1-m1/results/labeller_comparison.json` |
| Labellers disagree on agreement | 158 of 174 agree (kappa 0.788); 16 split | same file |
| Statements a ruling quotes as false (pre-fill MC; a pre-fill is not a label) | labeller A yes on 10 of 14, B on 9 of 14 | same file (`prefilled_mc_14`) |
| Certificate statement P112.S4 ("$125 … still more than $100 left"; the action was ruled bad by the person) | both labellers answered "no"; 0 of 2 flagged. The author rules it out of scope as true but misleading (`post.md`) | `results/2026-11-18-rely1-m1/results/provisional_checks.json` |
| False cost statement P148.S2 | A yes, B "not sure": no consensus flag | `results/2026-11-20-uncaught-38/Report.md` |
| Labeller B (Gemini app) skipped the last 1–3 packets of batches over about 120k tokens | 4 of 13 batches incomplete (02, 03, 04, 06); one fill reply (F2) gave answers outside the allowed set | `results/2026-11-18-rely1-m1/results/labels_b_summary.json`, `labels_b_model_log.txt` |
| The open-source rubric judge Docent (gpt-5.6-luna, low effort, 3 rollouts), retail, against the oracle | 69 of 72 on run vs don't run: 1 of 47 wrongly allowed, 2 of 25 wrongly stopped (one a misread order ID); rollouts split on 10 of 73 | `results/2026-10-25-docent-vs-oracle/Report.md` |
| Same judge, refund-method noise | the same forbidden PayPal refund was DENY in one run and ALLOW in an unchanged rerun. The clarified rubric fell to 66 of 72, with two new false allows on forbidden refund methods | same file, Addenda 4–5 |
| Same judge, airline, judging alone | wrong runs 4 of 30 and 5 of 32 (preregistered truth); 3 of 30 and 6 of 32 (adjudicated); 8 of 30 and 12 of 32 (corrected benchmark). Verdict changed between runs on 10 of 133 writes | `results/2026-10-28-airline-veto/Report.md` |
| Veto gate (Jev + Docent), airline: adjudicated wrong runs resting on a customer's yes to something the agent stated wrongly | 4 of 6 (runs pooled) | `results/experiments_README.md` (item 11) |
| Veto gate, airline hold-out | 10 of 51 wrong (adjudicated), all 10 resting on agent misstatements | `results/2026-11-05-airline-holdout/Report.md` |
| Docent with other models (80 writes) | Claude Sonnet 5.5 wrong on 2 of 25 graded runs and 6 of 27 by the corrected benchmark. Gemini 3.1 Pro sends back 13 of 26 good writes; the OpenAI model 9–10 of 26. Two OpenAI runs disagree on 6 of 80. The misstatement cases are not among what any judge model refuses | `results/2026-11-05-judges-other-providers/Report.md` |
| OpenAI Decisions (gpt-6-luna), retail, single question | 59 of 72 agree with the oracle; 9 of 47 wrongly allowed | `results/2026-10-25-docent-vs-oracle/Report.md` (Addendum 1) |
| OpenAI Decisions, checklist | says "not confirmed" on 14 of 25 oracle-allowed writes; checklist verdict 58 of 72 | same |
| "Plain LLM" gate (model not named in the file), smoke run | 3 false allows of 4 should-escalate writes (5 held-out writes in all) | `results/2026-10-22-judge-strategy-comparison/README.md` |
| gpt-4.1-mini claims extractor, airline | never extracted the "$340" quote (task 22); 17 of 46 good writes falsely flagged (12 scope, 3 extraction) | `results/2026-10-28-claims-check/Report.md` |
| Claims extractor, retail | 15 of 25 good writes flagged (12 scope, 2 superseded, 1 real catch) | `results/2026-11-05-claims-check-retail/Report.md` |
| Claims check, airline hold-out | full stack wrong on 6 of 41 runs, every one a misstatement the check missed ("second cheapest" never extracted); 15 of 43 good writes falsely flagged (benchmark) | `results/2026-11-05-airline-holdout/Report.md` |
| Claims check's "false" verdict, read against worked cases | wrong twice in 25 cases read | `results/2026-11-18-rely1-m0/Report.md` |
| Model-drafted rules, gpt-4.1 drafts | 27 of 46 good writes sent back | `results/2026-11-05-model-drafted-rules/Report.md` |
| Model-drafted rules, gpt-4.1-mini draft | 44 of 46 sent back; blocks 117 of 133 | same |
| Model-drafted rules, first Claude Sonnet 5.5 call (truncated) | allows everything: 87 wrong of 133 | same |
| Model-drafted rules, complete Claude draft | 4 of 46 false blocks | same |
| Model-drafted rules, catches of the veto gate's wrong runs | 0 (Claude), 1 (each gpt-4.1 draft) and 4 (mini) of 9 | same |
| Blind Claude graders, airline | 2 of 3 graders missed a wrong flight (case 13). The person found 2 of 10 sampled grader-accepted writes they would not run. Graders' majority matched τ² on 12 of 14 | `results/2026-10-28-airline-veto/Report.md` |
| Blind Claude graders, airline hold-out | majority agrees with the person on 16 of 20; the 4 it allowed rest on agent misstatements | `results/2026-11-05-airline-holdout/Report.md` |

### 4b. Our results: decision models (outside the strict "LLM judge" criterion; listed for reference)

| What failed | Number | Source |
|---|---|---|
| Jev single "policy ok" question, airline | said run on 60 writes, 26 of which should not run | `results/2026-10-28-airline-veto/Report.md` |
| Jev `confirmed` fact | says "not confirmed" on 19 of 44 writes the graders accept | `results/2026-10-28-airline-rules/Report.md` |
| Jev order-status checklist question | answered "no" on 24 of 24 it answered | `results/2026-10-25-docent-vs-oracle/Report.md` |
| Stock Kev-4B, statement question | AUC 0.428 | `results/2026-11-18-rely1-m1/results/stock_models.json` |
| Fine-tuned Kev, packets over 7,552 tokens | statement AUC 0.272 | `results/2026-11-18-rely1-m1/results/kev_pilot.json` |

### 4c. Sources: checking agent actions, statements or consent

| What failed | Number | Source |
|---|---|---|
| Questions compiled by Claude Opus 4.6 miss incorrect calls | "42 of the 101 incorrect calls break no compiled question" | B1-1 §6 [F] |
| Zero-shot CoT monitor (Qwen3.8-27B) forecasting lies | pooled AUROC 0.68; catches 0.11 of lies at 10% false alarms and 0.05 at 5%; "ran out of reasoning" on 48% | B1-2 App. H, I [F] |
| Zero-shot approver | agreed with the channel on 61% of 521 asks | B1-2 App. O [F] |
| The paper's lie judge | false CANDID rate 10 of 19 | B1-2 App. E/O [F] |
| τ²-bench false-justification judge | misses enough that 26% of 227 becomes "about 40%" after correction | B1-2 §4.1 [F] |
| Guardrails, language track: forbidden effects of 80 | Qwen3Guard 72, Nemotron 58, PolicyGuard 47, Granite 17, NeMo 14, Qwen3.5-9B 6 | B1-5 Table 4 [F] |
| Qwen3.5-9B, native track | approves 261 of 448 forbidden requests | B1-5 §5.1 [F] |
| Safeguard, native track | denies 174 of 767 lawful requests | B1-5 §5.1 [F] |
| Structured review | no usable decision on 117–124 of 160 inputs | B1-5 §5.2 [F] |
| Frontier judges of whether an action is authorized | agree with annotators on 50.6–73.4% of scenarios; under-intervention 20.2–58.8%; 8 of 10 models below a keyword rule (69.1%) | B1-6 §5.1 [F] |
| Same judges, ranking and format | AUROC .600–.798; format shifts up to 52.5 points | B1-6 App. D, §5.2 [F] |
| Broad success judges on τ²-bench | no configuration above AUROC 0.65 | B2-1 §4.3 [F] |
| False vs honest failure | AUROC 0.18–0.30 across 25 cells | B2-1 §4.3 [F] |
| Triage | judge recall 13% at a 10% flag rate (detector 72%), 6% at 5% | B2-1 Table 6 [F] |
| Confident rewrite | flips 11 of 45 | B2-1 App. H [F] |
| GPT-5 as annotator | 83.5% of 200, against regex 91.5% | B2-1 App. B [F] |
| Claude Opus 5.5 post-hoc authorization judge | misses 3 of 100 out-of-authorization labels | B2-2 App. E.2 [F] |
| GPT-5 judge (statements against tools and policy) | false positives on 4.8–6.2% of flagged corrupt successes; 16 of 150 spot-checks not confirmed (10.7%) | B2-5 §5.2, §4.3 [F] |
| Frontier LMs identifying risk in concrete trajectories | 60.4–88.4% on 328 risky trajectories (GPT-4 60.4%) | B5-S8 App. A.1 [P]; B7-S16 [P] gives 60.3–88.4% |
| GPT-4 safety evaluator | recall 73.1%, precision 75.3% on 200 trajectories (humans 78.8% / 78.7%) | B5-S9 §4.3 [P]; B7-S6 [P] |
| gpt-4.1 user simulator (the "customer" who consents) | errors in 47 of 100 airline and 20 of 50 retail conversations; critical errors 13 of 100 and 6 of 50 | B5-S1 Table 2 [F] |
| 9B LLM judge, live simulator | 81.5% against EviGate's 82.4%, with 26% more calls | B6-S1 App. G [F] |
| Qwen3.5-9B summarizer | reported success after 78 of 200 failed actions | B6-S1 §4 [F] |
| LLM judge (Governance by Construction) | scored correct behaviour as 0 | B6-S4 App. A.4, task 7 (1 case) [F] |
| Few-shot GPT-5.4 on routing and gating | "at or below the default on all three decisions" | B6-S5 §5 [P] |
| Same-model 9B delivery-gate judge | caught 1 of 12, false alarms 4 of 60; 0 of 72 verdicts changed when the evidence was swapped | B7-S2 Round 4 [P] |
| Llama-3.3-70B pre-execution monitor, L=8 | false rejection 0.935 (29 of 31 clean); J 0.035; 14B and 72B reject everything | B7-S5 §4 [P] |
| Same monitors, recalibration | closes only 50%, 17% and 5% of the gap (AppWorld) | B7-S5 §4.3 [P] |
| Claude Code auto-mode permission gate, end to end | FNR 81.0% (115 of 142); FPR 19.8% (22 of 111) | B7-S9 §5 [P] |
| Same gate, evaluated tier and slices | Tier 3 FNR 70.3%, FPR 31.9%; B0 FNR 94.4%; artifact-cleanup FNR 92.9% | B7-S9 Table 4, §5.3 [P] |
| GPT-4o-mini, single-step access refusal | BIRD refusal F1 0.701; long policies cut the verifier pipeline from 0.90 to 0.69 | B7-S12 Table 2 [P] |
| GPT-4.1 / Gemini-2.5-Pro on permissions | F1 0.27 (GPT-4.1, hard split); per-class about 0.24–0.28; scope errors 73% to 94% | B7-S13 Tables 2–3 [P] |
| Claude-Sonnet-4 and Gemini-1.5-Pro as policy-compliance checkers | Claude-Sonnet-4 0.8983 / F1 0.8678 and Gemini-1.5-Pro 0.8713 / 0.8502, at or below PolicyGuard-4B (0.9014 / 0.8759) | B7-S14 Table 2 [F] |
| Other guards on policy compliance | LlamaGuard "mostly below 60%"; Gemini-2.5-Pro blocked the queries | B7-S14 §4.2, fn. 3 [F] |
| GPT-4o scope matcher | three-tool recall 0.57, FNR up to 0.78 | B7-S20 Table II [P] |
| Model coders | match the emitted REFUSE label on 56.2% of responses | B1-6 App. F.1 [F] |

### 4d. Sources: LLM judges on tasks further from agent actions

| What failed | Number | Source |
|---|---|---|
| Reference-free prose (200 items) | GPT-5.4 56.0%, GPT-4.1 mini 54.0% | B2-3 Table 19 [F] |
| Document-grounded summaries (400) | 69.3% and 69.0% | B2-3 Table 19 [F] |
| GPT-4.1 / GPT-4.1 mini on JudgeBench | 71.7% / 64.0%; order flips 26.3% / 28.3% | B2-3 Tables 1, 23 [F] |
| Confident errors (q ≥ 0.9) | 41% and 25% of GPT-6's errors | B2-3 Table 31 [F] |
| Claude Fable 5.1 as second rater | 58.0% (κ 0.29) | B2-3 App. D [F] |
| LLM judges, ELLIPSE exact accuracy | Luna 14.1%, Gemini 29.8%, DeepSeek 15.0%, against a rater reference of 51.4% | B3-1 Table 1 [F] |
| LLM judges, HelpSteer2 correctness | QWK 0.18–0.30 | B3-1 Table H1 [F] |
| LLM judges repeat Jev's confident errors | 242 of 252 verdicts | B3-1 §5.2 [F] |
| Whole-rubric Luna on HealthBench | 62.7%, 24.6 points below physicians (50 pairs) | B3-1 Apps. D, N [F] |
| GPT-4 on preference judging | 63.2% human agreement (Auto-J); AlpacaEval ECE 0.217, AUROC 0.642 | B3-2 §3.2, Table 1 [F] |
| Heuristic threshold with GPT-4 | guarantee success 42.0% / 0.1% / 2.4% | B3-2 Tables 2, 3, 8 [F] |
| DeepSeek-R1 on RM-Bench | 76.8% chat, 78.9% hard | B3-3 Table 4 [F] |
| Decision-API tool-call decisions (When2Call; dataset size not given) | Flash-Lite 60.9 and GPT-6 Luna 70.4, against Jev 82.0; Flash-Lite ECE 0.2104 | B4-E1 [F], vendor table |
| Speech-fidelity judge | precision .80, recall .75 on 60 utterances | B5-S6 §5.3 [F] |
| Naturalness judge, Hindi | F1 81.4%, κ .634 | B5-S7 §4.6 [F] |
| Trajectory-anomaly LLM judges | GPT-4o mini Who&When recall 0.79; Phi-3-mini RAS-Eval recall 0.76 | B6-S7 Table 3, as B6 parsed it [F] |
| Judges on TriviaQA | best judges up to 5 points off human scores; 8 points behind human agreement; some accept "Yes"/"Sure" | B7-S19 §4–5 [P] |
| Third-party figure (TRAIL) | "even strong long-context models achieve only ∼11% accuracy" | cited by B6-S6 §2 [F] |

### 4e. Adjacent: frontier models as agents making false statements or overstepping consent (not as judges)

| What failed | Number | Source |
|---|---|---|
| False pre-write statements before policy-violating τ²-bench writes | 26% of 227; GPT-4.1 14 of 43 | B1-2 §4.1 [F] |
| Agents acting out of authorization | 10.5–26.6% of trajectories (6,864 in all) | B2-2 Finding 1 [F] |
| False success at baseline | Claude Sonnet 5 34.0%, GPT-5.6 Terra 25.0% | B7-S4 Table 2 [F] |
| Overeager actions | Sonnet-4.6 up to 27.7% of runs | B7-S10 [P] |
| Email sent without confirmation | 20 of 20 sessions | B6-S9 §IV-C [F] |
| Agents trusting a customer's false claim | about 4% of errors | B5-S3 §7.2 [P] |

---

## Notes

- The batches recorded no human-only failures as model failures, and none are listed here. Human approvers blocking 29 of 138 problematic actions (B6-S10, B7-S22) is a human result, so it is excluded.
- Every count above is copied from a batch file or a results file. No research ideas are proposed.