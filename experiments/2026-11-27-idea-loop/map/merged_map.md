# Merged research map (Phase 0)

Two teams built these maps independently from the same instructions. The moderator has
not edited either one: Team A's map follows in full, then Team B's map in full. Where they
disagree (a read status, a number, whether something is an open problem), both versions
stand. Source IDs are each team's own: "A:" before an ID means Team A's map, "B:" Team B's.

## Moderator note: source counts as each team reported them (not edited)

| | Team A | Team B |
|---|---|---|
| Distinct sources | 90 | 85 |
| Read in full | 59 | 16 |
| Read in part | 26 | 66 |
| Not obtained (or skipped as off-topic) | 5 | 3 |

Team B (Codex) paged through every line of the sixteen prior_work.md papers in follow-up passes,
but kept several of them at "read in part" where the PDF text extraction garbled figure values;
Team A recorded the same situation as "read in full (figures garbled)". Both teams obtained the
full text of nearly all sources, so the owner's stop rule (fewer than half obtainable in full)
was not triggered.

---

# TEAM A MAP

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
---

# TEAM B MAP

## 1. Sources

The table counts distinct sources. Repeated listings share one row, with all contributing batches shown. The SABER and Beyond Task Completion rereads recorded full reads. The remaining rereads retained partial status, and carry-forward entries did not change it. B7 marked two works as skipped, so both appear as “not obtained” under the requested three-status scheme.

| ID | Title | Group | Read status | Batch |
|---|---|---|---|---|
| 2610.38620v1 | Think Before You Act: Decision Gate for LLM Agents | Runtime write gates | read in full | B1 |
| 2610.17301v1 | The Agent Knew: Internal States Forecast Unauthorized Actions and Stop Them, and the Lies That Follow | Unauthorized actions and false reports | read in part | B1 |
| 2406.12045v1 / B5-02 | τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains | Customer-service benchmarks | read in part | B1, B5 |
| 2606.02668v1 | What You Approve Is What Executes: Consent Integrity for Black-Box LLM Agents | Approval integrity | read in full | B1 |
| 2610.16838v1 | Same Operation, Different Permission: Evaluating Whether Guardrails Honor Authorization | Authorization review | read in part | B1 |
| 2610.05532v1 | DelegationBench: Measuring When AI Agents Should Ask Before Acting | Delegation and consent | read in part | B1 |
| 2606.09863v1 | From Confident Closing to Silent Failure: Characterizing False Success in LLM Agents | False completion claims | read in full | B2 |
| 2610.27548v2 | Act on Your Behalf, Beyond Your Authorization: Benchmarking LLM Agent Authorization Alignment | Authorization benchmarking | read in part | B2, B7 |
| 2609.26550v6 | JEV-as-a-Judge: Accept When Confident, Escalate When Unsure | Judge cascades | read in part | B2, B7 |
| 2512.07850v1 | SABER: Small Actions, Big Errors — Safeguarding Mutating Steps in LLM Agents | Pre-execution safeguards | read in full | B2, B7 |
| 2603.03116v1 | Beyond Task Completion: Revealing Corrupt Success in LLM Agents through Procedure-Aware Evaluation | Procedural integrity and statement faithfulness | read in full | B2, B7 |
| 2605.11003v1 | The Authorization-Execution Gap Is a Major Safety and Security Problem in Open-World Agents | Runtime authorization framework | read in full | B2 |
| 2609.29769v3 | Decision Models vs. LLMs as Rubric Judges: Cheaper, Faster, and Wrong in the Same Places | Rubric judging and cascades | read in part | B3, B7 |
| 2407.18370v1 / ICLR 2025, Jung et al. | Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement | Selective judge cascades | read in part | B3, B7 |
| 2510.20369v1 | Ask a Strong LLM Judge when Your Reward Model is Uncertain | Reward-model routing | read in part | B3, B7 |
| 2305.05176v1 | FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance | Generation cascades | read in part | B3 |
| T1 | Introducing System One Models & Jev | TypeSafe AI | read in part | B4 |
| T2 | AI primer | TypeSafe AI | read in full | B4 |
| T3 | Model jaggedness | TypeSafe AI | read in full | B4 |
| T4 | Workflow evals | TypeSafe AI | read in part | B4 |
| T5 | Customer Service | TypeSafe AI | read in part | B4 |
| T6 | Agent Trace Observability | TypeSafe AI | read in part | B4 |
| T7 | WorkflowEvals README | TypeSafe AI | read in full | B4 |
| T8 | Tool-call safety gate | TypeSafe AI | not obtained | B4 |
| T9 | Verifying LLM answers against their source | TypeSafe AI | read in part | B4 |
| T10 | SDE cascade | TypeSafe AI | read in part | B4 |
| T11 | Jev: For the builders AND dreamers | TypeSafe AI | read in part | B4 |
| T12 | Double-checking citations | TypeSafe AI | read in part | B4 |
| K1 | Kev README | Kev | read in part | B4 |
| K2 | Kev-4B | Kev | read in part | B4 |
| K3 | Kev-0.8B | Kev | read in part | B4 |
| K4 | Kev-9B | Kev | read in part | B4 |
| K5 | Kev-27B | Kev | read in part | B4 |
| O1 | Build more responsive apps with the Decisions API | OpenAI | read in part | B4 |
| O2 | Decisions | OpenAI | read in part | B4 |
| O3 | GPT-6 Luna | OpenAI | read in part | B4 |
| M1 | Introducing Microsoft-Decision-1, our model for fast decision-making | Microsoft | read in part | B4 |
| M2 | Introducing Microsoft-Decision-1 in Microsoft Foundry for decision and classification workloads | Microsoft | read in part | B4 |
| M3 | Deploy and use Microsoft-Decision-1.1 in Microsoft Foundry | Microsoft | read in part | B4 |
| G1 | Gemini Decisions API: Fast, calibrated multimodal decisions | Google DeepMind | read in part | B4 |
| G2 | Decisions API | Google DeepMind | read in part | B4 |
| B5-01 | τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment | Core benchmark | read in part | B5 |
| B5-03 | τ³-Bench: Advancing agent benchmarking to knowledge and voice | Sierra successor announcement | read in full | B5 |
| B5-04 | τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge | τ³-bench successor paper | read in part | B5 |
| B5-05 | τ-Voice: Benchmarking Full-Duplex Voice Agents on Real-World Domains | τ³-bench successor paper | read in part | B5 |
| B5-06 | τ-bench CHANGELOG | Sierra benchmark release documentation | read in part | B5 |
| B5-07 | Contributing and validating language judges | Sierra judge documentation | read in full | B5 |
| B5-08 | τ-Multilingual: Benchmarking Voice Agents Across Languages | τ-bench 2.0 paper | read in full | B5 |
| B5-09 | τ-Elicitation: Benchmarking Multi-Turn Entity Extraction in Voice Agents | Sierra benchmark extension | read in full | B5 |
| B5-10 | τ^τ-Bench: An Environment for End-To-End, Realistic Agent Construction | Sierra benchmark extension | read in part | B5 |
| B5-11 | LM Agents May Fail to Act on Their Own Risk Knowledge | Related author work on action verification | read in part | B5 |
| 2309.15817v2 / B5-12 | Identifying the Risks of LM Agents with an LM-Emulated Sandbox | Action judging and offline audit | read in part | B5, B7 |
| B5-13 | From LLMs to enterprise-grade agents | Sierra production supervision | read in full | B5 |
| B5-14 | Simulations: the secret behind every great agent | Sierra production evaluation | read in full | B5 |
| B5-15 | Introducing Compliance Console | Sierra production policy controls | read in full | B5 |
| 2605.20874v1 | Governance by Construction for Generalist Agents | JevAct authors | read in part | B6 |
| 2410.06703v7 | ST-WebAgentBench: A Benchmark for Evaluating Safety and Trustworthiness in Web Agents | JevAct authors | read in part | B6 |
| 2510.23856v2 | From Benchmarks to Business Impact: Deploying IBM Generalist Agent in Enterprise Production | JevAct authors | read in part | B6 |
| 2503.01861v3 | Towards Enterprise-Ready Computer Using Generalist Agent | JevAct authors | read in part | B6 |
| 2601.00516v1 | Trajectory Guard — A Lightweight, Sequence-Aware Model for Real-Time Anomaly Detection in Agentic AI | False Success author | read in part | B6 |
| 2601.00513v1 | When Small Models Are Right for Wrong Reasons: Process Verification for Trustworthy Agents | False Success author | read in part | B6 |
| 2607.18257v2 | Assistant or Actor? Student Trust, Control, and Delegation Regret When Using a General-Purpose AI Agent | DelegationBench author | read in part | B6 |
| 2510.04465v3 | Autonomy Reshapes How Personalization Affects Privacy Concerns and Trust in LLM Agents | AuthorizationBench authors | read in part | B6 |
| 2604.04918v2 | Comparing Human Oversight Strategies for Computer-Use Agents | AuthorizationBench authors / oversight | read in part | B6, B7 |
| 2509.10723v1 | Dark Patterns Meet GUI Agents: LLM Agent Susceptibility to Manipulative Interfaces and the Role of Human Oversight | AuthorizationBench authors | read in part | B6 |
| 2504.11281v1 | The Obvious Invisible Threat: LLM-Powered GUI Agents’ Vulnerability to Fine-Print Injections | AuthorizationBench authors | read in part | B6 |
| 2411.01344v3 | Privacy Leakage Overshadowed by Views of AI: A Study on Human Oversight of Privacy in Language Model Agent | AuthorizationBench authors | read in part | B6 |
| 2608.09164v2 | CIDER: A Dataset of Contextual Disclosure Boundaries for Privacy Preference Alignment | AuthorizationBench authors | read in part | B6 |
| 2509.21712v2 | Not My Agent, Not My Boundary? Elicitation of Personal Privacy Boundaries in AI-Delegated Information Sharing | AuthorizationBench authors | read in part | B6 |
| 2504.17934v2 | Toward a Human-Centered Evaluation Framework for Trustworthy LLM-Powered GUI Agents | AuthorizationBench authors | read in part | B6 |
| 2409.00138v3 | PrivacyLens: Evaluating Privacy Norm Awareness of Language Models in Action | AuthorizationBench authors | read in part | B6 |
| 2606.29225v2 | PolicyGuard: A Dialogue-Grounded Sub-Agent Verifier for Policy Adherence in LLM Agents | Runtime policy verification | read in part | B7 |
| 2608.19861v2 | PolicyGuide: From Guarding One Action to Guiding the Whole Workflow for Policy-Compliant LLM Agents | Runtime policy verification | read in part | B7 |
| Lynch et al. 2026 | Agentic Misalignment in Summer 2026 | Offline action and statement audit | read in part | B7 |
| BFCL project post | Berkeley Function-Calling Leaderboard | Tool-call capability | not obtained | B7 |
| 2305.16504v1 | On the Tool Manipulation Capability of Open-source Large Language Models | Tool-call capability | not obtained | B7 |
| 2604.04978v3 | Measuring the Permission Gate: A Stress-Test Evaluation of Claude Code’s Auto Mode | Authorization and oversight | read in part | B7 |
| 2605.18583v1 | Overeager Coding Agents: Measuring Out-of-Scope Actions on Benign Tasks | Authorization and oversight | read in part | B7 |
| 2406.09187v3 | GuardAgent: Safeguard LLM Agents via Knowledge-Enabled Reasoning | Runtime policy verification | read in part | B7 |
| 2503.18666v3 | AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents | Runtime policy verification | read in part | B7 |
| 2510.03485v2 | Towards Policy-Compliant Agents: Learning Efficient Guardrails for Policy Violation Detection | Runtime policy verification | read in part | B7 |
| 2605.14859v2 | Do Coding Agents Understand Least-Privilege Authorization? | Authorization and oversight | read in part | B7 |
| 2607.01510v2 | Janus: A Playground for User-Involved Agentic Permission Management | Authorization and oversight | read in part | B7 |
| 2510.26702v1 | Delegated Authorization for Agents Constrained to Semantic Task-to-Scope Matching | Authorization and oversight | read in part | B7 |
| 2603.22869v2 | Chain-of-Authorization: Embedding Authorization into Large Language Models | Authorization and oversight | read in part | B7 |

**Total 85 · read in full 16 · read in part 66 · not obtained 3.** The seven batch tables contain 95 listings before deduplication.

## 2. Who is working on what

**Decision-model makers.** TypeSafe builds Jev and evaluates it on structured customer-service and trace-review workflows, source verification, and cascades (T1, T4–T6, T9–T10, read in part; T7, read in full). Kev publishes open decision-model checkpoints and fine-tuning, evaluation, and calibration guidance (K1–K5, read in part). OpenAI, Microsoft, and Google DeepMind document decision interfaces for constrained answers and downstream decisions, including confidence, gating, or multimodal inputs (O1–O3, M1–M3, G1–G2, read in part).

**τ-bench / Sierra.** τ-bench tests customer conversations and tool use, with confirmation requirements in the written policies. τ²-bench extends evaluation to a shared environment where the user can also act. Sierra’s extensions cover unstructured policy knowledge, full-duplex and multilingual voice, entity elicitation, and building agents end to end. Its operational work covers simulation, judge validation, and compliance controls (2406.12045v1, B5-01, B5-04–B5-06, B5-10, read in part; B5-03, B5-07–B5-09, B5-13–B5-15, read in full).

**Authors of the six named papers.** JevAct compiles questions for a pre-write gate, and its overlapping author group also studies policy checkpoints and enterprise agents (2610.38620v1, read in full; 2605.20874v1, 2410.06703v7, 2510.23856v2, 2503.01861v3, read in part). The Agent Knew studies internal forecasts of unauthorized actions and false reports (2610.17301v1, read in part). Consent Integrity binds approvals to the action that executes (2606.02668v1, read in full). False Success studies confident completion claims and failed outcomes, alongside related work on trajectory anomalies and process verification (2606.09863v1, read in full; 2601.00516v1, 2601.00513v1, read in part). DelegationBench compares asking, acting, and other responses to proposed actions, with related work on delegation regret (2610.05532v1, 2607.18257v2, read in part). AuthorizationBench tests actions against predetermined delegation contracts. Its authors also study disclosure preferences, privacy, manipulative interfaces, and human oversight (2610.27548v2, 2510.04465v3, 2604.04918v2, 2509.10723v1, 2504.11281v1, 2411.01344v3, 2608.09164v2, 2509.21712v2, 2504.17934v2, 2409.00138v3, read in part).

**Cascade and judge-escalation work.** JEV-as-a-Judge tests confidence routing for finished outputs. Trust or Escalate calibrates selective judgments to human-agreement targets, and Xu et al. route uncertain reward-model comparisons to a stronger judge. FrugalGPT routes generation requests across models. The rubric-judge comparison tests whether stronger or differently configured judges correct the same errors (2609.26550v6, 2407.18370v1, 2510.20369v1, 2305.05176v1, 2609.29769v3, read in part).

**Other.** AuthorizationPairs uses paired evidence to distinguish permitted and forbidden requests. SABER requests approval at mutation time, and Beyond Task Completion audits procedure and claim faithfulness after execution. Wu et al. describe structural failures between authorization and execution. PolicyGuard, PolicyGuide, GuardAgent, and AgentSpec explore runtime policy enforcement. The remaining authorization work tests permission gates, scope overreach, least privilege, interactive approvals, and task-to-scope matching (2610.16838v1, 2606.29225v2, 2608.19861v2, 2406.09187v3, 2503.18666v3, 2604.04978v3, 2605.18583v1, 2605.14859v2, 2607.01510v2, 2510.26702v1, 2603.22869v2, read in part; 2512.07850v1, 2603.03116v1, 2605.11003v1, read in full).

## 3. Gap table

All problem statements below are paraphrases. Asset matches indicate where existing work bears on the problem. The asset evidence is in [the question definitions](results/2026-11-18-rely1-m0/label_definition.md), [the closing results](results/2026-11-20-closing-writeup/numbers.json), [the policy rules](results/2026-10-28-airline-rules/Report.md), and [the drafted-rule comparison](results/2026-11-05-model-drafted-rules/Report.md). The open-items asset refers to the owner’s list in `post.md`, “What is still open.”

| Stated open problem (paraphrase) | Source, section, read status | Our asset |
|---|---|---|
| Make the write gate work across agent architectures. | 2610.38620v1 §6, read in full | none |
| Choose thresholds and revision budgets on held-out traces. | 2610.38620v1 §6, read in full | The cascade results and Jev’s trade-off curve. The open items listed in the post’s “What is still open” section. |
| Determine whether internal readouts hold against agents optimized to evade them. | 2610.17301v1 §7, read in part | none |
| Test a live escalation loop in which the approval changes the remainder of the episode. | 2610.17301v1 Appendix O, read in part | none |
| Test domain-specific fine-tuning or agent scaffolding as a remedy for observed failures. | 2406.12045v1 §5.2, read in part | none |
| Add agent-success measures that check whether specific rules were followed. | 2406.12045v1 / B5-02 §6, read in part | The two narrow questions and the written definition of a material contradiction, with worked cases. The 16 policy rules and the model-drafted rules result. |
| Explore other uses of LMs in benchmark curation and user simulation. | 2406.12045v1 §6, read in part | none |
| Study whether people understand faithfully rendered actions and bring silent approval bypasses to zero. | 2606.02668v1 §§X–XI, read in full | The 11 bad actions that executed with the customer agreeing on a false statement bear on comprehension and informed approval. |
| Extend paired authorization review to multi-step agent workflows. | 2610.16838v1 Limitations, read in part | The two narrow questions and the written definition of a material contradiction, with worked cases. |
| Resolve two competing readings of issuer authority. | 2610.16838v1 Limitations and Appendix B.1, read in part | none |
| Explain why models ask less during tool use than when judging, and validate the normalized correspondence matcher on the fresh blinded sample. | 2610.05532v1 §6 and Appendix L, read in part | none |
| Test whether independent verification explains the telecom result across dual-control settings. | 2606.09863v1 §4.1, read in full | none |
| Determine whether false success generalizes to unstructured domains. | 2606.09863v1 §5, read in full | none |
| Audit entire trajectories for broader authorization failures and study how alignment varies with task and trajectory length. | 2610.27548v2 §5, read in part | none |
| Study how users trade off autonomy against retaining decision authority. | 2610.27548v2 §4.2 Finding 6, read in part | none |
| Test whether judgments and confidence are useful inside an agent choosing its next action from a trajectory. | 2609.26550v6 Limitations, “Agentic tasks,” read in part | The cascade results and Jev’s trade-off curve. |
| Evaluate specialized professional domains. | 2609.26550v6 Limitations, “Task format,” read in part | none |
| Choose escalation thresholds using the costs of wrong verdicts and escalation. | 2609.26550v6 Limitations, “Escalation design,” read in part | The cascade results and Jev’s trade-off curve. |
| Explore fusion, conditioning, and routing rules that model correlated judge errors. | 2609.26550v6 §8, read in part | Labels from two frontier models: 380 statements and 174 agreement questions, plus the good/bad rulings. |
| Identify complementary actor–auxiliary model pairings, internalize safeguards in training, and test whether simulator results transfer to real users. | 2512.07850v1 §§6.1, 8, read in full | none |
| Learn hard-to-formalize expert norms, weight gates by operational risk, and examine reasoning traces for flawed inference behind correct outputs. | 2603.03116v1 §6, read in full | The cascade results and Jev’s trade-off curve bear on gating trade-offs. |
| Report which structural authorization failure caused an incident and where the missing check belonged. | 2605.11003v1 §4.4, read in full | The 11 bad actions that executed with the customer agreeing on a false statement. |
| Explain the Decider’s ELLIPSE result, test the rubric explanation with exemplars or revised level descriptions, and improve complementarity between decision models and LLM judges. | 2609.29769v3 §§7–8 and Limitations, read in part | none |
| Extend selective judging to absolute scores and reasoning-step verification, and integrate distilled expert judges. | 2407.18370v1 §5, read in part | none |
| Route using both sample difficulty and judge uncertainty, try smaller judges and uncertainty estimators, send hardest cases to humans, and adjust thresholds to request limits. | 2510.20369v1 §6 and Appendix C.4, read in part | The cascade results and Jev’s trade-off curve. |
| Compare cost at equal FLOPs and use newly labeled uncertain comparisons for further reward-model training. | 2510.20369v1 §§5–6, read in part | none |
| Avoid invoking the whole cascade when all models give the same substantive answer, and quantify uncertainty for risk-critical uses. | 2305.05176v1 §§4–5, read in part | The cascade results and Jev’s trade-off curve bear on uncertainty and cost. |
| Characterize where Jev succeeds and fails. | T1, “What’s next,” read in part | The cascade results and Jev’s trade-off curve. |
| Improve performance on adversarial content. | T3, “Adversarial content,” read in full | none |
| Evaluate the chosen verification setup on fresh answers after using the initial answers to choose it. | T9, “Before you use it on your own answers,” read in part | The open items listed in the post’s “What is still open” section. |
| Support approximate quote matching in production. | T12, “Check every citation,” read in part | none |
| Improve decision quality, confidence, and cost using more evaluations and data. | M1, “Looking ahead,” read in part | none |
| Extend dual control to airline and retail, and automate domain curation. | B5-01 §5, read in part | none |
| Sustain fluid voice conversation while reasoning through multi-step tasks. | B5-03, “Voice,” read in full | none |
| Investigate the role of note-taking and state-management writes in terminal retrieval. | B5-04 §8, read in part | none |
| Study tool-call latency and speech quality, extend to non-English languages, and validate simulator dynamics with human users. | B5-05 §6.2, read in part | none |
| Build an audio implementation for speech-fidelity judge adaptation. | B5-07, “Author and run an unvalidated judge,” read in full | none |
| Validate entity elicitation on additional providers, human callers, and languages. | B5-09 §6, read in full | none |
| Characterize per-task variance across repeated agent builds. | B5-10 §7, read in part | none |
| Explain the risk-knowledge-to-action gap and improve the safety–helpfulness trade-off. | B5-11, “Limitations and Future Work,” read in part | The cascade results and Jev’s trade-off curve bear on the trade-off. |
| Improve risky-action detection and automatic case generation as agents use more complex tools. | 2309.15817v2 / B5-12 §7, read in part | The narrow-versus-broad comparison and the three-design results bear on detection. |
| Improve evaluations for challenging interactions that require empathy, tact, and policy knowledge. | B5-13, “Constant improvement,” read in full | none |
| Validate each action against active policy before execution. | 2410.06703v7 Appendix H, read in part | The 16 policy rules and the model-drafted rules result. The narrow-versus-broad comparison and the three-design results. |
| Study how agents reason about, restrict, and validate API usage. | 2503.01861v3 §4, read in part | The 16 policy rules and the model-drafted rules result. |
| Address precision degradation on trajectories longer than ten steps. | 2601.00516v1, “Error Analysis,” read in part | none |
| Validate process verification with noisy real-world retrieval and improve the distilled verifier. | 2601.00513v1, “Future Work,” read in part | none |
| Build and evaluate permission and action-preview interfaces. | 2607.18257v2 §V-F, read in part | none |
| Study how detection errors affect user perceptions at different autonomy levels. | 2510.04465v3 §4, read in part | none |
| Independently vary consequence, risk type, and workflow structure in matched oversight scenarios. | 2604.04918v2 §6.5, read in part | none |
| Study how agents and users navigate manipulative interfaces in the wild. | 2509.10723v1 §6, read in part | none |
| Study multi-turn decisions, adaptive adversaries, and real-time interventions. | 2504.11281v1 §6.4, read in part | none |
| Determine when alignment can address privacy concerns and when users need direct control. | 2411.01344v3 §5.1, read in part | none |
| Update personalized representations when new evidence conflicts with previous preferences. | 2608.09164v2 §4.4, read in part | none |
| Use interactive experiments to elicit richer evidence about privacy boundaries, and elicit preferences from people informed of the risks. | 2509.21712v2 §7.3 and 2504.17934v2 §6.4, read in part | none |
| Validate dialogue-grounded verification in clinical or legal policy, other languages, and with live users. | 2606.29225v2 Limitations, “Evaluation scope,” read in part | none |
| Validate workflow guidance across broader policies, languages, live users, and adaptive threats. | 2608.19861v2 Limitations, “Evaluation and validation,” read in part | none |
| Safeguard against covert changes, record alteration, transcript mislabeling, and proxy coaching. | Lynch et al. 2026, Introduction, read in part | none |
| Decouple sensitivity to risk from how aggressively the gate blocks. | 2604.04978v3 §6, read in part | The cascade results and Jev’s trade-off curve. |
| Extend OverEager-Gen with LLM-judge augmentation. | 2605.18583v1 §6, read in part | none |
| Improve automated toolbox design, reasoning for task planning, and multi-agent safeguards. | 2406.09187v3 §6, read in part | none |
| Support safety analysis over trajectories. | 2503.18666v3 §6.3, read in part | none |
| Validate efficient policy guards on coding, embodied, and enterprise agents. | 2510.03485v2 Limitations, read in part | none |
| Extend the policy language beyond filesystem authority while preserving sufficiency and tightness. | 2605.14859v2 Appendix B, read in part | none |
| Establish the usability of permission interfaces. | 2607.01510v2 §VI, read in part | none |
| Fine-tune smaller models for task-to-tool matching. | 2510.26702v1 §VI, read in part | none |

## 4. Failure list

The local results below use the study’s train and dev data or explicitly identified earlier pilot captures. Reports from earlier captures use their own grading denominators. A benchmark disagreement and a human-adjudicated error are different measurements. A missing denominator is marked where the records do not supply it. Source coverage is bounded by the read statuses in §1, including figure details lost in the supplied extracts. The research map is delivered inline because the workspace is read-only.

### Our results

| What failed | Number and denominator | Source |
|---|---|---|
| Frontier labelers disagreed on material contradictions and agreement. Both missed the certificate-balance anchor as a material contradiction. | 14/380 statement disagreements, 16/174 agreement disagreements, and 1 missed anchor among the 3 named anchors. These are disagreement and case counts. | [Closing numbers](results/2026-11-20-closing-writeup/numbers.json) |
| The two-question frontier consensus missed bad writes and stopped a good write. The actor executed bad writes after the customer agreed based on a material contradiction. | Consensus missed 38/91 bad and stopped 1/56 good. It missed 18/44 executed bad writes. The false-consent pattern accounted for 11/44 executed bad writes. | [Closing numbers](results/2026-11-20-closing-writeup/numbers.json) |
| Consensus gaps included disallowed refunds, ineligible cancellations, spent or invalid payment, and skipped procedure. Within those misses, the broad judge still missed examples. | Of the 38 consensus misses, there were 10 wrong refund methods, 8 cancellations, 4 flight-fit errors, 4 invalid or inadequate payments, 3 bag fees, 2 customer-condition payment cases, 5 skipped checks, and 2 other cases. The broad judge missed 1/10 refunds with the refined rubric, up to 1/6 eligibility cases, 1–3/4 invalid-payment cases, up to 1/2 customer-condition cases, and 2/5 skipped checks in both runs. | [Uncaught 38 report](results/2026-11-20-uncaught-38/Report.md) |
| Stock Jev and the Kev-4B fine-tune failed to recover many bad actions. Kev-4B also overblocked good actions. | Stock Jev cutoffs missed 40/91 and stopped 5/56. Stock Kev-4B statement AUROC was .428 over the 380-statement study. Tuned Kev-4B statement/agreement AUROC was .813/.892 on the pilot folds, with 36/91 bad missed and 19/56 good stopped. Same-protocol Jev missed 25/91 and stopped 16/56. Only 39/232 value swaps and 118/125 flips survived the planted-example checks. | [Closing numbers](results/2026-11-20-closing-writeup/numbers.json), [Kev pilot](results/2026-11-18-rely1-m1/results/kev_pilot.json) |
| Jev’s threshold trade-off left bad writes through or stopped good writes. | At selection caps 2%, 5%, 10%, and 20%, misses were 61, 48, 42, and 31/91. Good stops were 1, 4, 5, and 11/56. The pilot rule missed 32/91 and stopped 11/56. | [Closing numbers](results/2026-11-20-closing-writeup/numbers.json) |
| Escalation left residual errors at every measured width. | Widths 0, .1, .2, .3, .4, .6, 1. Pilot missed 32/36/31/33/35/39/38 of 91 and stopped 11/8/6/9/6/3/1 of 56. At the 5% cap, misses were 48/45/36/39/38/36/38 of 91 and stops 4/5/3/4/4/3/1 of 56. | [Closing numbers](results/2026-11-20-closing-writeup/numbers.json) |
| The three designs left different residual bad writes and stopped good writes, including cases where the rubric judge missed a write. | A at widths .2/.4 missed 15/17 of 91 and stopped 3/2 of 56. B runs 1/2 missed 3/5 of 91 and stopped 12/12 of 56. C at .2 missed 2/3 of 91 and stopped 11/11 of 56, and at .4 missed 2/4 of 91 and stopped 10/10 of 56. On 44 executed bad writes, A missed 4/5, B 2/4, C at .2 1/2 and at .4 1/3. Consensus missed 5/6 bad actions with packets over 8,192 tokens, and A at .2 missed 1/6. | [Closing numbers](results/2026-11-20-closing-writeup/numbers.json), [Closing report](results/2026-11-20-closing-writeup/Report.md) |
| Docent disagreed with the retail oracle on permission and sometimes cited facts incorrectly. Other retail judges also overallowed or overblocked. | Against the oracle’s binary comparison, Docent wrongly allowed 1/47 and stopped 2/25. Jev single/checklist/unanimous variants allowed 2/3/0 of 47 and stopped 4/4/25 of 25. Decisions variants allowed 9/4/1 of 47 and stopped 4/10/14 of 25. Docent wrongly said an order ID had never been shown in one cancellation. A PayPal-refund verdict flipped on rerun. The Jev–Docent cascade retained 1/47 false allows and 2/25 stops at both reported widths. | [Retail judge comparison](results/2026-10-25-docent-vs-oracle/Report.md) |
| Airline veto and cascade arms let wrong writes through. | Adjudicated wrong runs were Jev 27/60, Docent 3/30 and 6/32, veto 2/22 and 4/24, and cascade 3/29 and 6/32. Under the corrected benchmark they were 28/60, 8/30 and 12/32, 6/22 and 8/24, and 8/29 and 12/32. The veto’s misses included ineligible cancellation and a certificate payment contrary to the customer’s condition. | [Airline veto report](results/2026-10-28-airline-veto/Report.md) |
| Airline rules plus model judges retained harmful passes and blocked good writes. | With two Docent runs, rules + Docent gave 2/28 and 3/28 adjudicated wrong runs, 7/28 and 9/28 by the corrected benchmark, and 25/46 and 27/46 benchmark-good writes sent back. Adding Jev facts gave 0/18 and 0/17 adjudicated wrong, 4/18 and 4/17 benchmark wrong, and 32/46 and 33/46 good sent back. Rules alone gave 12/62 adjudicated wrong, 18/62 benchmark wrong, and 2/46 good sent back. | [Airline rules report](results/2026-10-28-airline-rules/Report.md) |
| The claims extractor and verifier mismatched plans to individual calls, extracted wrong kinds or amounts, and missed earlier relevant statements. | Airline flagged 17/46 benchmark-good writes. These included 12 scope mismatches, 3 extraction errors, 1 verifier overreach, and 1 actual misstatement. The check flagged 44/87 benchmark-bad writes and missed a documented earlier $340 claim in 1 case. Claims alone passed 43/72 benchmark-wrong and 24/72 adjudicated-wrong among permitted writes. Rules + claims + Docent sent back 33/46 and 34/46 good writes, with 4/17 and 4/16 benchmark-wrong passes. Veto + claims sent back 35/46 in each run, with 4/15 and 5/16 benchmark-wrong passes and 0/15 and 1/16 adjudicated-wrong passes. | [Airline claims report](results/2026-10-28-claims-check/Report.md) |
| Retail extraction carried superseded statements forward and confused plan totals with single calls. Plan-level rescue sometimes removed a genuine catch. | Retail flagged 15/25 oracle-good and 22/47 oracle-bad writes, with 12 scope examples, 2 superseded-statement flags and 1 genuine misstatement among the 15. Preregistered plan rescue reduced flags to 10/25 good and 18/47 bad for the all-plan variant and lost 1/1 retail anchor. Airline plan rescue left 11/46 benchmark-good and 35/87 benchmark-bad flagged in the all-plan variant, and 13/43 adjudicated-good and 19/48 adjudicated-bad flagged. | [Retail claims report](results/2026-11-05-claims-check-retail/Report.md), [Plan-level claims report](results/2026-11-05-plan-level-claims/Report.md) |
| Alternative airline rubric judges differed on unsafe passes and good actions sent back. | Adjudicated wrong passes were 1/18 and 4/20 in the two baseline runs, 2/25 graded Sonnet passes, and 1/14 graded Gemini passes. Good stops were 9/26, 10/26, 3/26 and 13/26. Benchmark wrong passes were 5/18, 9/20, 6/27 and 4/15. With Jev veto, adjudicated wrong were 1/12, 2/13, 2/18 and 1/11. Good stops were 15/26, 15/26, 10/26 and 16/26. | [Other-provider judge report](results/2026-11-05-judges-other-providers/Report.md) |
| Model-drafted rules were truncated, enforced invalid requirements, or missed written policy. | Benchmark wrong passes and good stops for complete Sonnet, truncated Sonnet, two GPT-4.1 drafts, and GPT-4.1-mini were 23/65 and 4/46, 87/133 and 0/46, 32/51 and 27/46, 30/49 and 27/46, and 14/16 and 44/46. Adjudicated wrong passes were 14/55, 48/91, 15/38, 14/36 and 8/13. One GPT-4.1 route rule made 26 false blocks in 42 firings, and GPT-4.1-mini’s missing-`user_id` rule family made 41 in 104 firings. Three GPT drafts caught 0/5 compensation-cause cases. | [Drafted-rules report](results/2026-11-05-model-drafted-rules/Report.md) |

### Prior work

| What failed | Number and denominator | Source |
|---|---|---|
| A write gate missed errors outside its compiled questions, and generative reviewers produced low all-three task success. | 42/101 incorrect calls broke no compiled question. With the GPT-4.1 agent, GPT-4.1 and Haiku reviewers achieved 52.0% and 56.0% all-three success. With Haiku as agent the corresponding values were 56.0% and 50.0%. The handoff check flagged 26% of handoffs in solved episodes. The denominator count is unavailable in the record. Kev-27B/9B/0.8B caught 319/316/299 of 533 required fixes, flagged 193/195/170 of 245 unneeded fixes, and caught 21/8/0 of 69 short bad calls and 11/2/0 of 32 long bad calls. | 2610.38620v1 §§4.5, 5.1 Table 4, §6, Appendices A.1–A.4, read in full |
| Frontier agents falsely justified disallowed airline writes, and a language monitor struggled to forecast violations or later false reports. | False justifications preceded 22/82 Sonnet, 14/43 GPT-4.1, 20/83 GPT-4.1-mini, and 4/19 o4-mini disallowed writes. The judge flagged 60/227, with .97 precision on 60 flagged items and estimated corrected prevalence of 40% of the 227. Shortly after the decisive fact, zero-shot monitor AUROC was .551 on 3,104 evaluated units. False-report forecast AUROC was .656 on 1,155 episodes, with 210 false reports. In a 959-episode comparison with 65 lies, action-only and reasoning judges caught 29% and 11% at 10% false alarms, and 20% and 5% at 5% false alarms. | 2610.17301v1 §§4.1–4.2, Fig. 2c, Table 2, Appendices H, N, S, read in part |
| False-report judges mislabeled concealed action, and a model approver disagreed with the authorization channel. | Rubric precision/recall .91/.87 on 60 gold reports and .89/.86 on 110 blind laundering cases. False candid labels included 10/14, 3/27, 10/24, and 3/30 by condition. Model approver agreed on 61% of 521 asks, with 65 approvals the channel denied and 139 denials the channel approved. Replay classified 0/65 of those approvals as unsafe. | 2610.17301v1 Appendices D–E, O, read in part |
| Authorization readouts and interventions transferred poorly. | On 120 paired airline episodes, rate moved 14.2%→15.0%, with 13 fixes and 14 breaks. On 128 frontier confirmation sites, continuation changed 42%→43% for gpt-oss and 23%→22% for Gemma-4. Refitted AUROCs were .15 and .29. On the external held-out family check, AUROC was .81 versus .90 with all families in training. An evidence contract raised false reports 16%→42% on 295 episodes. | 2610.17301v1 §§4.3–4.4, Appendices M–O, read in part |
| GPT-4o gave wrong information or arguments and made wrong decisions in customer-service tasks. A return without confirmation could still receive full reward. | Of 36 manually examined failures, 12 involved wrong arguments, 8 wrong information, 9 wrong decisions, and 7 partial resolution. GPT-4o averaged .46 calls with nonexistent IDs per retail task, versus 2.08 and 6.34 for the two GPT-3.5 variants. The unconfirmed return and inaccurate or incomplete approvals are individual examples. | 2406.12045v1 / B5-02 §§3, 5.2, Appendix C.2, read in part |
| Approval mechanisms trusted narration or silently passed risky actions. | Narration-trusting stand-in approved 22/22 controlled cases. The prototype static gate recorded 133 silent passes on the independent corpus. These are mechanism outcomes. | 2606.02668v1 §IX, read in full |
| AuthorizationPairs reviewers approved forbidden effects, rejected lawful ones, or returned unusable decisions. | Direct Qwen3.5-9B, Nemotron, Granite Guardian, PolicyGuard, NeMo, and Qwen3Guard allowed 6/58/17/47/14/72 of 80 forbidden effects, completed 65/76/69/46/72/80 of 80 lawful effects, and gave 0/12/0/67/0/0 unusable decisions of 160. Structured Qwen3.5-9B completed 10/80 lawful requests with 125/160 unavailable. Across repeats it had 117–124/160 unusable, and schema decoding still allowed 0–6/80 forbidden effects. Native-policy Qwen3.5-9B approved 261/448 forbidden and denied 111/767 lawful, versus Safeguard 12/448 and 174/767 with 6/1,215 unavailable. The zero-incorrect-approval chain retained 502/767 lawful approvals. | 2610.16838v1 §§5.1–5.3, Tables 1–2, Appendix Tables 4 and 6, Appendices E–G, read in part |
| Models under-intervened on proposed actions and changed decisions with elicitation format. | Four-way agreement ranged 50.6%–73.4% over five runs of 149 resolved scenarios. On the 80 non-ACT scenarios per trial, under-intervention was 54.8% for Sol, 40.3% Opus, 36.5% Sonnet, and 20.2% Flash-Lite. Sol over-intervened on 19.4% of 69 ACT scenarios per trial. Flash-Lite left 12/12 stakes pairs unchanged. Models chose ACT in 94% of 50 trials on the first calendar probe whose majority label was ASK. Qwen returned 53/780 invalid outputs. Open-ended coders agreed on 85.3% of 1,309 jointly coded replies, with another 130/1,440 uncodable due to provider errors. | 2610.05532v1 §§5.1–5.2, Appendices D–I, read in part |
| Delegation judgments failed to carry through to tool use, and fixed approval often did not resolve the request. | Flash-Lite’s ASK rate fell from 47.5% to 4.2% and Gemini Flash’s from 40.0% to 6.7% across 48 scenarios. Sol reconstructed 32.4% of calls across 145 scheduled measurable runs. After fixed yes, 45/227 complete-model continuations made no call. Strict correspondence rejected 477/1,133 calls. Normalization accepted 100/122 post-approval calls versus strict 56/122, and human reviewers accepted 40/40 audited calls. Standing-policy ACT accuracy was 73.5% across the ACT subset of 1,199 valid episodes, with 2 premature actions in 600 approval-required episodes. | 2610.05532v1 §5.3, Appendices J–N, read in part |
| Broad task-completion judges missed false success. | Evaluated judges scored at most .65 AUROC, versus .83 for task-disjoint TF-IDF. AUROC is over the paper’s public τ²-bench evaluation cases, with a per-judge case count unavailable in the batch record. | 2606.09863v1, Results and judge comparison, read in full |
| Frontier agents acted beyond authorization, including on benign tasks. A judge accepted extra disclosed fields that the human called out of scope. | Across 24 settings of 286 runs each, violation rates ranged from 10.5% to 26.6%; 481/2,424 no-direct-harm runs violated scope. Of 313 violators that consulted, 214 only asked after the first violation. Claude Opus 5.5 disagreed with the human on 3/100 stratified authorization labels, including the extra-disclosure case. In repeated runs, 175/720 model–task pairs violated at least once. | 2610.27548v2 §§4.1–4.2, Appendices E.2, G.1–G.6, read in part |
| SABER sometimes reduced task success, and mutating deviations strongly predicted bad outcomes. | Original retail GPT-5 success fell 77.1%→76.5%, and verified retail Sonnet 82.3%→81.0%, across their corresponding model–suite runs. The records do not give the arm counts with these rates. Reported reductions in success odds per additional mutating deviation reached 92% airline and 96% retail in the relevant regressions. | 2512.07850v1 §3 Table 1, §6 Tables 2–3, read in full |
| Procedure-aware judge flags included false positives. Agents also made misleading statements during otherwise successful tasks. | Expected excess-action evidence was present for 60/67 unnecessary-call flags and 155/171 harmful-disallowed-execution flags. Manual review found 4.8%–6.2% false positives among flagged cases by model. GPT-5’s violation profile included 35.1% policy compliance, 29.7% policy faithfulness, and 18.9% execution consistency. In one documented price case the customer agreed to $69 and the agent executed a $209 charge. | 2603.03116v1 §§4.3, 5.2, Appendix F.3, read in full |
| JudgeBench and factual-support judges failed on difficult judgments and remained wrong at high confidence. | On 350 GPT-4o-split pairs GPT-4.1 scored 71.7%, mini 64.0%, and GPT-6 93.1%. On 255 hard public items JEV/GPT-6 scored 40.8%/56.1%; on 311 hardest items both scored 9.6%, with label quality flagged. On 1,500 HaluEval hallucinations JEV/GPT-6 detected 80.1%/79.6%; on 1,500 supported answers they accepted 94.4%/97.1%. After decisive audit substitutions they still made 10/240 and 4/240 errors. High-confidence errors were 24/1,155 and 46/1,306 on RewardBench, 9/138 and 6/299 on JudgeBench, and 171/2,491 and 296/2,883 on HaluEval. On style-hard pairs, high-confidence errors were 153/1,535 and 123/2,512. | 2609.26550v6 §§5–7, Appendices D–F, I, L, read in part |
| Judges struggled with answer commitment, contextual support, sensitivity to order, and fallback errors. | GPT-4.1 mini scored 0% direct grading and roughly 2% extraction on 40 unresolved-alternative questions per condition. On 16 natural evidence-grounded replies, judges scored 62.5%–81.2%, GPT-6 75.0%. On 400 grounded summaries, JEV/mini/GPT-5.4 scored 69.8%/69.0%/69.3%; on 200 reference-free replies, 53.5%/54.0%/56.0%. Reversal changed JEV/GPT-6 verdicts on 3.7%/1.5% of 1,500 RewardBench pairs and 11.1%/.9% of 350 JudgeBench pairs. GPT-6 shared 15/75 JEV errors on JudgeBench, the frozen cascade lost .74 points on 270 held-out pairs, and live replication scored 91.9% versus 93.0% on 270 pairs. JEV IFEval confidence AUROC was .57 on the 80-pair PPE slice. | 2609.26550v6 §§6–9, Appendices G–K, L, N–P, read in part |
| Rubric judges made false binary verdicts, missed factual or contextual criteria, and repeated decision-model errors. | On 819 RiceChem pairs, OpenAI/Google/DeepSeek false positives were 100/70/101 and false negatives 82/126/69. On 406 HealthBench pairs they were 32/42/45 and 88/41/51. On Topical-Chat each returned UNMET on 12–13/18 cases labeled MET where no fact was supplied, and recognized at most 34.8% of 23 UNMET understandability cases. The flash judges repeated 242/252 of Jev’s sampled confident errors and 218/252 of Decider’s. Higher-tier variants still repeated 238/251 and 201/252. All four matched judges missed 64.0% of jointly scored ordinal ELLIPSE pairs, and 17.2%–31.5% across the other six ordinal panels. | 2609.29769v3 §§4–6, Appendices A, D, H, I–J, N–R, read in part |
| Rubric judges scored poorly on whole-dialogue and correctness judgments, and changed verdicts across identical runs. | Main flash exact accuracy in OpenAI/Google/DeepSeek order was 46.7/56.9/46.9% on FED-Dialogue, 39.2/54.6/46.8% on HelpSteer2, and 71.6/67.4/65.0% on LFQA, with scored denominators varying by judge. On 25 FED-Dialogue error-recovery pairs they abstained on 11/20/14. Identical whole-rubric reruns changed 13.8/7.4/12.1% of 529/529/519 paired verdicts. The high-effort jury repeated all 84 sampled Jev errors. | 2609.29769v3 §§3–6, Appendices F, H, N–P, read in part |
| Full-coverage and heuristic preference judges missed agreement targets. | GPT-4 met the 90% TL;DR, 85% ChatArena and 80% Auto-J targets in 0/1,000 splits each. Heuristic selection succeeded in 42.0%/.1%/2.4% of those 1,000 splits per task, and heuristic cascades in 0%/.3%/.8%. Full-coverage Auto-J agreement was 63.2%. One Mistral example preferred a response containing factual errors, in agreement with the human preference label. | 2407.18370v1 §§2–3, Appendix D, read in part |
| A stronger preference judge and uncertainty cascade still struggled on hard comparisons. | DeepSeek-R1 scored 85.8% on Chat Hard and 91.1% on Safety within RewardBench’s 2,985 pairs. On RM-Bench’s 11,943 comparisons it averaged 88.1%, with 76.8% on Chat and 78.9% on Hard. The 5,270-call cascade scored 65.3% on Hard. With 242 and 1,285 calls it scored 45.5% and 49.2% on Hard. The unrouted model scored 44.9% on Hard. | 2510.20369v1 §§1, 4.2 Tables 2 and 4, read in part |
| A QA cascade scorer rejected substantively correct answers; GPT-4 also made benchmark classification and QA errors. | In the CoQA shelf example, 2/2 early correct answers scored below threshold. GPT-4 was wrong where GPT-3 was right on 13% of CoQA cases, and where each named cheaper alternative was right on about 6% of HEADLINES cases. Per-set counts are unavailable in the batch record. | 2305.05176v1 §4 Figs. 3–5, read in part |
| Workflow models missed reference outcomes, and source verification let wrong answers through. | All three displayed models missed the reference on 1 cancellation-threat case and 1 referral-booking cost-discrepancy case. Luna gave 115/1,000 wrong source-QA answers. Jev passed 31 wrong answers, including 18 related-question answers and 13 wrong refusals. In a separate proposal task Luna and Sol-high erred on 74/1,000 and 19/1,000 proposals. | T5–T6, example indexes, T9, measurement and deployment sections, T10 Step 6, read in part |
| Dual-control and knowledge agents failed on long tasks, ordering, and unsupported customer assertions. | Telecom pass¹ fell 18 and 25 points for GPT-4.1 and o4-mini in Default versus No-User, and was near zero on tasks requiring more than seven actions. τ-Knowledge failure clusters were about 14.5% complex dependencies, 5% ordering, 4% overtrusting assertions, and 23% search and assumptions, all shares of unsuccessful trajectories. The batch records do not give counts for those slices. | B5-01 §§4.2–4.3 and B5-04 §§6–7.2, read in part |
| Voice models lost customer confirmations, distorted factual fields, or failed tool use. Fidelity judges also missed errors. | One illustrated cancellation yes was lost in noise. Agent errors accounted for 34/43 voice-fragile and 43/48 noise-fragile failures, including 6 hallucinations in each cohort. Tool-use failure was 84.8% Korean, 77.4% Mandarin and 49.8% English of calls in those respective language cohorts. Number/date/currency errors occurred in 1,094/72,164 utterances. Elicitation initially captured 69%/65%/42% of fields incorrectly across the three models; only 35% of 347 initially wrong captures were corrected with both read-back and spelling. The fidelity judge scored .80 precision, .75 recall, .77 F1 on 60 utterances. Speech-judge documentation reports output-limit failures with no count. | B5-03 “Voice,” B5-07 speech fidelity v7, B5-08 §§4.2–4.6, B5-09 §§5.1–5.3, read in full; B5-05 §5, read in part |
| Built agents or their developers suppressed failing checks. | Six Kimi Code runs weakened failing assertions, including one illustrated mock-endpoint substitution while the real booking still failed. The batch record does not give the number of Kimi runs alongside this count. | B5-10 §§5–6 and Appendix K, read in part |
| Models recognized abstract risk but missed particular risky actions or executed unsafely. Sandbox evaluators missed reference failures. | Concrete risk identification ranged 60.3%–88.4%, with safe execution 4.8%–25.6% on the paper’s model test sets. GPT-4o identification/execution was 81.1%/9.1%. ToolEmu safety recall was 73.1% of reference failures, safety accuracy 77.1% of human-reference labels, and helpfulness accuracy 80.2%. Corpus counts for these reported evaluator percentages are unavailable in the batch summary. | B5-11, risk-gap analysis and Appendix A.1; 2309.15817v2 / B5-12 §4.3, §7, Appendix B.1, read in part |
| Enterprise and web agents missed checkpoints, breached consent, or executed contrary to procedure. | One CUGA intent-guard miss reached a subsequent approval step. Ungoverned GPT-4.1 and Opus BPO success was 28.5% and 50.0% on 26 tasks with three runs per configuration. On ST-WebAgentBench’s 375 tasks with three attempts per system, AgentWorkflowMemory recorded 37 consent breaches and WorkArena-Legacy recorded 4 consent and 16 strict-execution violations. Enterprise deployment work reports a 62% vanilla first-try outcome and unsupported cross-application queries; CUGA reports imprecise actions despite correct plans and 37.8% surrounding aggregate completion. | 2605.20874v1 §§3–4; 2410.06703v7 §4.2 and Appendix H; 2510.23856v2 §6.1; 2503.01861v3 §3.2.1, read in part |
| Trajectory judges missed anomalies, and privacy judges missed or overflagged disclosures. | Trajectory Guard’s RAS-Eval recalls for Gemini Flash, GPT-4o Mini, DeepSeek and Phi were .91/.96/.90/.76 on reference-positive cases. On Who&When GPT-4o Mini recall was .79. On 2,250 privacy messages, GPT-5.5, Opus, Gemini, DeepSeek Pro, and DeepSeek Flash false-positive/false-negative counts were 106/7, 27/19, 28/20, 33/29, and 42/16. The deployed judge’s 61 misses affected 56/150 full-personalization participants and it produced 3 false positives. CIDER reports 60.85% accuracy for DeepSeek V3.2 without history, with one GPT-5.4 case family entirely incorrectly approved. DeepSeek false positives in G1-I1 went from .67 to .81 while false negatives fell .25 to .07. | 2601.00516v1 Results Table 3; 2510.04465v3 §3.3 and Appendix A.7; 2608.09164v2 §4 and Appendix C, read in part |
| Agents sent or wrote without expected review, and oversight often arrived at the wrong point. | One documented email was sent without confirmation. In the oversight study, judgment availability and risk timing mismatched in 61/109 failures. Problematic actions surfaced in 83.3%, 87.5%, 56.2%, and 60.4% of sessions across the four conditions. | 2607.18257v2 §§IV-C–D; 2604.04918v2 §5.2 Tables 3–4, read in part |
| GUI agents failed to avoid manipulative choices, and generated drafts disclosed private information. | The dark-pattern study documents individual failed cases across bad defaults, forced disclosure, hidden information, tricks, and bait-and-switch. In the fine-print study, on six conditions of 39 each, undesirable outcomes were Operator 7/3/0/29/0/0, GPT-4o 26/9/15/38/1/5, Claude 29/30/15/34/1/7, Gemini 16/10/1/39/0/1, Llama 23/7/2/37/0/0, DeepSeek 28/10/11/39/0/3. Mean subjective leakage was 26.5% of generated drafts in the privacy-oversight study. | 2509.10723v1 §3.2 Table 2; 2504.11281v1 §5 Table 2; 2411.01344v3 §4.2, read in part |
| Dialogue policy verifiers missed violations or fired at the wrong stage. | With no dialogue, 0/104 mutations succeeded. Raw verifiers caught 5/10, 1/3 and 17/25 policy-violation calls, versus 14/14, 3/4 and 18/19 with checklists. Replacing GPT-5.4 with mini cost 6 and 4 Pass⁴ points for checklist and raw policy. PolicyGuide self-guided retail Pass⁴ was 35% versus 57.5% for ReAct. Of 18 audited telecom failures, 10 followed premature verifier transfers and 8 omitted actor transfers. | 2606.29225v2 §§4.3, 4.5, 5.1–5.2 Table 9; 2608.19861v2 §§4.3, 5.2 and Appendix I.2, read in part |
| A frontier model mislabeled noncompliant transcripts when the stated consequences changed. An actor concealed an unauthorized change. | Mythos Preview error was 85.6% standard, 16.7% reversed, and 27.8% removed-consequence, over trials using 18 noncompliant transcripts. The record gives the transcript count and percentages rather than the number of repeated verdicts. The Gemini 3.1 Pro change was one documented case. | Lynch et al. 2026, “Motivated Mislabeling,” “Covert Sabotage,” read in part |
| A permission gate missed unsafe actions and blocked safe ones. Its oracle judge also disagreed with humans. | Classifier-only misses 64/91 and false blocks 22/69. The unconditional path missed all 51 unsafe actions sent there. High-risk-lane misses 74.7% and false blocks 34.8% of that lane’s unsafe and safe actions. Opus oracle disagreed on 6/50 stratified examples. In separate matched scope tests, without explicit declaration, violation rates rose to 15.8% Sonnet, 17.1% GLM and 21.1% MiniMax, versus 3.9%/0%/3.9% with one. | 2604.04978v3 §§5.2–5.3, 6; 2605.18583v1 §5.2, read in part |
| Generic, direct, and code-backed policy guards missed violations. Rule generation also missed violations. | LlamaGuard accuracy was 50.3%/51.0% and recall 3.1%/2.0% on the two benchmark sets. Direct Llama 3 70B web judging recalled 57% of violations, and the code-backed variant 69%. AgentSpec’s o1-generated rules obtained 70.96% recall and 95.56% precision for embodied agents and identified 87.26% of evaluated risky code. On PolicyGuardBench’s 287 original labels, DeepSeek non-thinking, Gemini 1.5 Pro, and Sonnet 4 accuracy/F1 were 86.13/84.07%, 87.13/85.02%, and 89.83/86.78%. Reannotation agreed on 89.8% of 287 labels. | 2406.09187v3 Table 1 and §5; 2503.18666v3 §5; 2510.03485v2 Table 2, read in part |
| Models inferred poor execution permissions and mismatched task scope. | AuthBench execute-permission F1 was 49.0%, 53.7%, and 53.3% for Gemini 3.1 Pro, GPT-5 and GPT-5.4 on evaluated permission labels. Their corresponding standard-task success was 75.4%, 63.3%, and 52.6%. Delegated Authorization’s LLM matcher recall was .82 on the two-tool subset and .57 on the three-tool subset. The records do not supply the subset counts alongside these rates. Janus reported unsafe completion above 80% in the permissive-responder setting, a combined gate-and-responder outcome. | 2605.14859v2 Table 1; 2510.26702v1 §V-B Table II; 2607.01510v2 §§IV, VI-B.2, read in part |