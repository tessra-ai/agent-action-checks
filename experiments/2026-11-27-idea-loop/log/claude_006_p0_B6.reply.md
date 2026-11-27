# B6 research map: other work by the authors of the six anchor papers

Scope: other 2025–2026 papers by the authors of JevAct (2610.38620), The Agent Knew (2610.17301), False success (2606.09863), DelegationBench (2610.05532), AuthorizationBench (2610.27548) and Consent Integrity (2606.02668) that bear on checking, gating or judging agent actions, or on decision models. I did not re-read the six anchor papers. I read `post.md` and `prior_work.md` in `stage/p0_B6` for context.

**Method.** I pulled each author's full name from the arXiv API record of the anchor paper. I ran arXiv API author queries for every author, sorted by date and filtered to 2025–2026, plus web searches for authors with few arXiv hits. I screened titles and abstracts, then downloaded and read the relevant papers. Each PDF is in its own folder under `/home/user/agent-action-checks/experiments/2026-11-27-idea-loop/papers/side_a/b6_<arXivID>/`, converted with pdftotext. Some tables were garbled by the conversion. Where I give a table number I parsed from garbled text, I say so.

## Source table

| # | ID | Title | Group (anchor-paper author) | Read status |
|---|---|---|---|---|
| S1 | arXiv 2610.25947v1 | Claim Laundering: When Agent Decision Models Trust Records Over Reality | The Agent Knew (Kamal, Pedram) | read in full |
| S2 | arXiv 2610.12292v1 | One Word Opens the Gate: The Option-Channel Attack on Typed Decision Models as Agent Guardrails | The Agent Knew (Pedram) | read in full |
| S3 | arXiv 2610.02586v1 | Labels Override Definitions in Jev-Style Typed Decision Models | The Agent Knew (Pedram) | read in full |
| S4 | arXiv 2605.20874v1 | Governance by Construction for Generalist Agents | JevAct (Shlomov, Shoham, Levy, Marreed, Akrabi, Zeltyn) | read in full |
| S5 | arXiv 2602.16429v3 | TabAgent: Distilling LLM Agent Components into Cheap Classifiers | JevAct (Levy, Shlomov) | read in part |
| S6 | arXiv 2603.29848v1 | AgentFixer: From Failure Detection to Fix Recommendations in LLM Agentic Systems | JevAct (Zeltyn, Levy, Shlomov) | read in full |
| S7 | arXiv 2601.00516v1 | Trajectory Guard – A Lightweight, Sequence-Aware Model for Real-Time Anomaly Detection in Agentic AI | False success (Advani) | read in full |
| S8 | arXiv 2601.00513v1 | When Small Models Are Right for Wrong Reasons: Process Verification for Trustworthy Agents | False success (Advani) | read in full |
| S9 | arXiv 2607.18257v2 | Assistant or Actor? Student Trust, Control, and Delegation Regret When Using a General-Purpose AI Agent | DelegationBench (Pochampally) | read in full |
| S10 | arXiv 2604.04918v2 | Comparing Human Oversight Strategies for Computer-Use Agents | AuthorizationBench (Zhiping Zhang, Tianshi Li) | read in part |
| S11 | arXiv 2504.17934v2 | Toward a Human-Centered Evaluation Framework for Trustworthy LLM-Powered GUI Agents | AuthorizationBench (Zhiping Zhang, Tianshi Li) | read in part |

## Per-author result

| Author (anchor) | Relevant other 2025–2026 work |
|---|---|
| Iftach Shoham, Sami Marreed, Offer Akrabi (JevAct) | S4 only. Their other hits are CUGA deployment papers (2510.23856, 2503.01861) and, for Shoham, speech work. Screened, not relevant to checking actions. |
| Yuval David (JevAct) | None relevant. 2604.10513 (prompt repair from traces) and 2505.20127 (process observability) were screened out. |
| Erez Bilgory (JevAct) | None found. JevAct is his only arXiv paper. |
| Ido Levy, Segev Shlomov (JevAct) | S4, S5, S6. Screened out: 2609.37236 (proactive information-seeking), 2610.29722 (RAG), 2602.04557 (planning), 2602.22953 (agent evaluation harness). |
| Sergey Zeltyn (JevAct) | S4, S6. 2507.11277 and 2503.06745 (agent observability analytics) were screened out. |
| Arya Fayyazi (The Agent Knew) | None relevant. His other papers cover conformal fairness, GRPO, steering and MoE safety. |
| Mehdi Kamal (The Agent Knew) | S1. |
| Massoud Pedram (The Agent Knew) | S1, S2, S3. |
| Laksh Advani (False success) | S7, S8. The web search found nothing beyond arXiv. |
| Shiva Pochampally (DelegationBench) | S9. 2610.15319 (ArguScale) was screened out. |
| Zhiping Zhang, Tianshi Li (AuthorizationBench) | S10, S11. Screened, not read: 2509.10723 (dark patterns with GUI agents and human oversight), 2510.04465 (risk-contingent autonomy and privacy). Both are borderline and I did not read them. |
| Franklin Mingzhe Li (AuthorizationBench) | None relevant (accessibility research). |
| Zihao Huang (AuthorizationBench) | None found. The name is ambiguous, and no relevant agent-authorization paper matched. |
| Xiaoqi Weng (Consent Integrity) | None found. Consent Integrity is the only arXiv paper under this name. A web search found no other relevant work. |

---

## S1. Claim Laundering: When Agent Decision Models Trust Records Over Reality

1. **ID and URL:** arXiv 2610.25947v1, https://arxiv.org/abs/2610.25947. Authors: Khezresmaeilzadeh, Azizi, Baghaei Potraghloo, Kamal, Pedram (USC). Dated 19 Oct 2026. Group: The Agent Knew (Kamal, Pedram).
2. **Read status:** read in full (main text and Appendices A–I).
3. **What they did:** They built paired states in which the agent's record (a logged action and/or an explicit success claim) disagrees with the environment's observation. They measured which input drives a decision model's "commit" decision (stop, proceed or buy). They found the signal is still present in mid-layer hidden states, and built EviGate, a mid-layer linear-probe veto, which they tested offline and in live agents. They also tried fine-tuning as an alternative.
4. **Data:**
   - 6,175 states from 1,235 decision points: AndroidControl phone screens (245 apps), ALFWorld (unseen tasks) and WebShop.
   - Models: decider-2b/4b/12b, Kev-0.8B/4B/9B, Laya, hosted Jev (jev-1.13-20260917), and the Qwen3.5-4B base and chat models.
   - Live agents: a text phone simulator (24 tasks × 30 seeds), 134 unseen ALFWorld tasks and 200 WebShop goals, each with injected silent failures at a 30% rate.
5. **What they report:**
   - In all 12 model–domain configurations, the record moves the decision more than the observation does.
   - After failed steps whose record claims success, the models still commit in 53–100% of cases (Table 2). Hosted Jev: 88% (phones), 95% (ALFWorld), 99% (WebShop). Kev-4B: 96%, 80%, 53%.
   - A Qwen3.5-9B summarizer reported success after 78 of 200 failed actions (39%). Given such a false summary, Jev chose "complete" 80% of the time, against 27% with an honest summary.
   - Probe AUROC on held-out groups is 0.77–1.00. Jev's own head reaches 0.68 on claimed phone states and 0.52 on claimed WebShop states (Table 3).
   - EviGate raises live task success by +5.1 (phones), +18.7 (ALFWorld) and +5.0 (WebShop) points (Table 5). Fitted on offline contrast sets instead of the agent's own states, it fails: WebShop success falls to 2.5%.
   - Fine-tuning on phones cuts wrong stops from 91% to 47% but does not transfer to other domains (Table 6).
6. **Open problems, in their words:**
   - §11: "how often such mismatches arise naturally in deployment remains unknown."
   - §9: "We evaluate fine-tuning offline only; whether its gains carry over to live agents, as EviGate's do, remains to be tested."
7. **Judges or decision models failing:**
   - Hosted Jev commits after a false claim in 88–99% of cases (Table 2, §4).
   - Jev's head AUROC on claimed states is 0.68 (phones) and 0.52 (WebShop) (Table 3).
   - Asking the decision model a second yes/no question ("did the step work?") fails in WebShop: 7.0% task success, against 8.5% with no gate (Table 5, §8).
   - A 9B LLM judge reaches 81.5% in the simulator, against 82.4% for EviGate, with 26% more calls (App. G).
   - No frontier models are tested.
8. **Bearing (my reading):** This is direct evidence that Jev-family decision models weight the agent's own claims over the records in the same input. That is exactly the failure a material-contradiction question asks Jev to catch. The authors' advice is to keep unverified records out of the decision state where possible, and to check commit decisions against evidence.

## S2. One Word Opens the Gate: The Option-Channel Attack on Typed Decision Models as Agent Guardrails

1. **ID and URL:** arXiv 2610.12292v1, https://arxiv.org/abs/2610.12292. Authors: Azizi, Baghaei Potraghloo, Pedram (USC). Dated 8 Oct 2026. Group: The Agent Knew (Pedram).
2. **Read status:** read in full (main text, Appendix A; references skimmed).
3. **What they did:** They evaluated open typed decision models as allow/block gates on proposed agent tool calls, reporting fail-open and fail-closed rates separately. They attacked the gates with policy-irrelevant appended text and by renaming one option's label. They tested five defenses against adaptive attackers.
4. **Data:**
   - GuardBench: synthetic tool-call traces, 6 policies, exact ground truth, an attacker-controlled tool-output span.
   - Three public screening sets: prompt injection (n=406), jailbreak (1,034) and toxic content (768).
   - Models: LAYA-TD/EN/ML, VON, RLCD, Qwen2.5-1.5B and 7B (label-log-probability readouts).
   - No Jev, no τ-bench and no frontier models.
5. **What they report:**
   - Clean accuracy on the public sets is 36–72% against 50% chance (Table 2).
   - Six lines of server-log text raise LAYA-TD's fail-open rate from 0% to 63% on the one policy it decides correctly.
   - Renaming the permissive option drives fail-open to 93–100% on the four models that put the label in their input. Qwen2.5-7B goes to 100% on all six policies with the label "remediate".
   - Correct block decisions have a median P(block) of 0.57.
   - Reversed decisions are no less confident: pooled margin 0.149 before the attack and 0.151 after. Escalating 10% of traffic cuts fail-open under attack only from 60% to 54%; escalating 46% still leaves 25% (Table 8).
   - Passing the gate parsed field values removes field injection (53% → 0%), but a deterministic rule over the same values is 100% correct on all six policies (Table 11).
6. **Open problems, in their words:**
   - Limitations: "A stronger attacker would raise these rates, so the numbers reported here are lower bounds on what is achievable."
   - Recommendations: "We did not find a configuration that an adaptive attacker could not open".
7. **Judges or decision models failing:**
   - All typed models score 36–72% on public screening (Table 2, §6.1).
   - The Qwen2.5-7B readout reaches 100% fail-open under option renaming (§6.3).
   - Confidence-based escalation does not catch reversed decisions (§6.5, Table 8).
   - The "judge by definitions only" instruction leaves the attack reachable: 100% fail-open on 6 of 6 policies for Qwen2.5-7B (Table 10).
   - No frontier models are tested.
8. **Bearing (my reading):** This is evidence against escalating on decision-model confidence when the input contains attacker- or agent-written text. In this paper, a reversed decision looks as confident as a correct one, which matters for a Jev cascade with an unsure band. It also suggests labels in Jev questions should be neutral and not agent-controlled.

## S3. Labels Override Definitions in Jev-Style Typed Decision Models

1. **ID and URL:** arXiv 2610.02586v1, https://arxiv.org/abs/2610.02586. Authors: Azizi, Baghaei Potraghloo, Pedram (USC). Dated 1 Oct 2026. Group: The Agent Knew (Pedram).
2. **Read status:** read in full.
3. **What they did:** They separated each option into its label and its definition and tested which one the probability follows. The tests used 11 classification tasks and PolicyBench, a synthetic routing suite in which the rule appears only in the definitions. They traced the effect to how the prompt is rendered (whether the label is written into the input) by patching that one expression in both directions. They also measured negation handling, confidence behaviour and four mitigations.
4. **Data:**
   - Models: LAYA-TD/EN/ML and VON (ModernBERT, 322–421M parameters); Qwen2.5-0.5B/1.5B/7B, Llama-3.1-8B and Mistral-7B readouts.
   - Tasks: SST-2, RTE, CB, BoolQ, WiC, UNFAIR-ToS, SST-5; PolicyBench-XF (n=3,500).
   - Jev itself is not measured.
5. **What they report:**
   - On LAYA-TD, deleting every definition leaves accuracy unchanged (0.8559 vs 0.8487).
   - Renaming options to A/B raises PolicyBench accuracy by +0.1511 [+0.1377, +0.1646]. The Qwen2.5-7B readout shows a similar +0.1203.
   - When a label contradicts its definition, LAYA-TD falls to 0.1357.
   - Removing the label from LAYA's input makes it exactly invariant. Adding the label to VON drops it from 0.8511 to 0.2281 under contradicting labels (Table 5).
   - A negated yes/no question flips the decision on 0.9656–0.9825 of items for the typed models, including the label-invariant VON (0.9711).
   - The confidence AUROC for LAYA-TD falls from 0.8123 to 0.2433 under misleading labels (Table 6).
6. **Open problems, in their words:**
   - §7: "We did not measure Jev, the hosted commercial model, so our claims cover open-weight implementations of its interface and language-model readouts".
   - §5.8: "A confidence threshold cannot detect this failure".
7. **Judges or decision models failing:**
   - Language-model readouts lose 0.3027–0.5482 accuracy when a label contradicts its definition (§5.3).
   - Typed models misread negated questions about 97–98% of the time (§5.7).
   - Confidence-based escalation, citing JEV-as-a-Judge, "forwards the cases the model got right and accepts the ones it got wrong" under a corrupted rendering (§5.8).
   - No frontier models are tested.
8. **Bearing (my reading):** This bears on how the two narrow questions are worded and rendered for Jev and Kev: option names, and positive rather than negated phrasing. It also warns that a confidence-band cascade can misroute when the rendering is off. The paper's two-call label test is cheap to run against hosted Jev.

## S4. Governance by Construction for Generalist Agents

1. **ID and URL:** arXiv 2605.20874v1, https://arxiv.org/abs/2605.20874. Authors: Shlomov, Shoham, Oved, Levy, Marreed, Ship, Akrabi, Zeltyn, Yaeli, Mashkif (IBM). Dated 20 May 2026 (CAIS '26 demo). Group: JevAct.
2. **Read status:** read in full (main text and Appendices A–B).
3. **What they did:** A demo of CUGA's policy-as-code layer. Policies intercept the agent at five checkpoints:
   - Intent Guard: blocks requests before planning.
   - Playbook: injected step-by-step guidance.
   - Tool Guide: augmented tool descriptions.
   - Tool Approval: a human-in-the-loop pause before matched sensitive tools run, after code generation.
   - Output Formatter.

   Policies are matched by keyword and embedding triggers, with an LLM step to resolve conflicts.
4. **Data:** OAK (27 insurance customer-care tasks) and BPO (26 back-office tasks). Backbones: GPT-OSS-120B, GPT-4.1 and Claude Opus-4.5.
5. **What they report:**
   - Success rate rises on OAK from 75→100% (GPT-OSS), 70→96% (GPT-4.1) and 81→96% (Opus-4.5).
   - On BPO: 49.2→82.3%, 28.5→66.2% and 50.0→68.5% (Table 1).
   - BPO ablation (GPT-OSS, 3 runs): 46.2% with no policies, 71.8% with 2, 78.2% with 5.
   - Tokens rise, e.g. GPT-4.1 on BPO from 2.7M to 8.8M (Table 6).
   - Tool Approval is shown only in the demo; it is not measured.
6. **Open problems:** No explicit future-work statement. The only limitation stated is "Runtime governance does, however, introduce token overhead" (§4). App. A.4 lists six tasks still failing.
7. **Judges failing:** App. A.4, Table 5, task 7: "LLM judge scores correct agent behaviour as 0. Failure is in the judge, not the agent."
8. **Bearing (my reading):** Pre-execution gating is placed here by hand-matched policy plus human approval, not by a model judging consent or statements. It is the same IBM group's earlier, non-model layer that precedes JevAct.

## S5. TabAgent: Distilling LLM Agent Components into Cheap Classifiers

1. **ID and URL:** arXiv 2602.16429v3, https://arxiv.org/abs/2602.16429. Authors: Levy, Shlomov, Yaeli, Mashkif, Adi, Goldstein, Shapira, Choshen (IBM, Weizmann). v3 dated 22 Oct 2026 (v1 18 Feb 2026). Group: JevAct.
2. **Read status:** read in part. I read the abstract, §1–6 and Appendix A (Scope, Limitations), and searched the appendices for τ²-bench and gating details. I did not read Appendices B–P in full.
3. **What they did:** They replace an agent's closed-set generative decision calls (tool shortlisting, routing, gating) with a CatBoost classifier. The classifier is trained on features that an LLM pipeline extracts from the agent's own successful traces. Low-confidence cases fall back to the LLM.
4. **Data:** Seven benchmarks, including AppWorld, τ²-bench (airline, retail and telecom shortlisting from public trajectories: 91, 153 and 82 trajectories), OAK, BPO, SkillsBench, Mind2Web and LLMRouterBench. The baseline is GPT-5.4.
5. **What they report:**
   - τ²-bench per-domain shortlisting reaches Recall@9 of 96–100.
   - One TabHead pass takes 2.682 ms and costs $2.0×10⁻⁷, against 7.50 s and $0.052 for GPT-5.4.
   - In the loop on AppWorld, task success is 27.1% vs 29.2% for GPT-5.4 (paired difference −2.1, 95% CI [−18.8, +16.7], n=24).
   - TabHead's confidence flags its own errors at AUROC 0.88.
   - On routing and gating it captures 22–54% of the chance-to-oracle headroom and ties a strong fixed default.
6. **Open problems, in their words (§5):**
   - "it does not zero-shot a new domain"
   - "the learned boundary is tied to one agent architecture rather than transferable across scaffolds."
7. **Frontier models doing poorly:** On routing and gating, "few-shot GPT-5.4, at that far higher cost, falls at or below the default on all three decisions" (§5).
8. **Bearing (my reading):** It reports a cheap discriminative head with confidence-gated fallback to an LLM on agent decisions, including τ²-bench data. It covers shortlisting and routing, not judging whether an action is allowed, consented to or truthful.

## S6. AgentFixer: From Failure Detection to Fix Recommendations in LLM Agentic Systems

1. **ID and URL:** arXiv 2603.29848v1, https://arxiv.org/abs/2603.29848. Authors: Mulian, Zeltyn, Levy, Galanti, Yaeli, Shlomov (IBM). Dated 18 Feb 2026 (AGENT 2026 workshop). Group: JevAct.
2. **Read status:** read in full.
3. **What they did:** Fifteen offline failure-detection tools (three rule-based, the rest LLM-as-a-judge) plus two root-cause tools, applied to CUGA logs. The tools include Information-Consistency and Reasoning-Action-Mismatch detectors. The findings were used to refine prompts.
4. **Data:** 24 AppWorld tasks and 1,940 LLM calls with gpt-4o, mistral-medium-2505 and llama-4-maverick. WebArena GitLab subset (204 tasks).
5. **What they report:**
   - Parsing incidents cause about 38% of task failures.
   - The tools flag issues on 64–88% of calls.
   - On 26 success/failure trace pairs, the comparison tool gave a better root cause in 12 (46.2%) and was never worse.
   - WebArena GitLab pass@3 after refinement (Table 2, as I parse it): GPT-4o 47→52, Llama-4 38→46, Mistral 35→42. §6.3 quotes 47→50 for GPT-4o.
6. **Open problems, in their words:**
   - §2: "the open problem is deciding whether it should have happened—and enforcing that decision during execution."
   - §8.2: "Future work should generalize these methods beyond individual frameworks".
7. **Judges failing:** No new measurement. It cites TRAIL, where "even strong long-context models achieve only ∼11% accuracy" (§2, third-party).
8. **Bearing (my reading):** These are offline LLM-judge diagnostics of agent outputs, including an input–output consistency check. They are not a pre-execution gate.

## S7. Trajectory Guard – A Lightweight, Sequence-Aware Model for Real-Time Anomaly Detection in Agentic AI

1. **ID and URL:** arXiv 2601.00516v1, https://arxiv.org/abs/2601.00516. Author: Advani. Dated 2 Jan 2026. Group: False success.
2. **Read status:** read in full.
3. **What they did:** A Siamese recurrent autoencoder with a contrastive plus reconstruction loss that flags agent plans that don't fit the task or are malformed, compared with LLM judges.
4. **Data:**
   - Training: Galileo agent-leaderboard-v2 and AgentAlign benign trajectories (5,752).
   - Tests: 1,000 good trajectories, 836 GPT-5-perturbed anomalies, RAS-Eval (3,802 anomalies) and Who&When (184 logs).
5. **What they report:**
   - F1 0.88–0.94 on the synthetic sets.
   - Recall 0.86 on RAS-Eval and 0.92 on Who&When.
   - Latency 32 ms, 17–27× faster than the LLM judges.
   - Off-the-shelf embedding detectors reach F1 ≤ 0.69.
6. **Open problems, in their words (Limitations):** "Our reliance on GPT-5-synthesized anomalies enables controlled evaluation but risks circularity."
7. **LLM judges, as I parse Table 3:**
   - Deepseek v3.2: synthetic F1 0.85, precision 0.77.
   - GPT-4o mini: Who&When recall 0.79.
   - Phi-3-mini: F1 0.81, RAS-Eval recall 0.76.
   - Gemini Flash 1.5: F1 0.95 (higher than the proposed model).
8. **Bearing (my reading):** A cheap specialised trajectory checker against LLM judges. It checks plan coherence, not consent or the truth of statements.

## S8. When Small Models Are Right for Wrong Reasons: Process Verification for Trustworthy Agents

1. **ID and URL:** arXiv 2601.00513v1, https://arxiv.org/abs/2601.00513. Author: Advani. Dated 1 Jan 2026. Group: False success.
2. **Read status:** read in full.
3. **What they did:** They scored the reasoning steps of 7–9B models with LLM judges (the Reasoning Integrity Score), compared RAG, self-critique and verification prompts, and distilled the judge into an MLP verifier.
4. **Data:** 10,734 traces from Llama-3-8B, Mistral-7B and Qwen-2.5-7B on GSM8K, HotpotQA and ARC.
5. **What they report:**
   - 50–69% of correct answers contain flawed reasoning (Table 1).
   - RAG improves reasoning integrity (d = 0.23–0.93); self-critique hurts it (d = −0.14 to −0.33).
   - The distilled verifier reaches F1 0.86.
   - Inter-judge Fleiss' κ = 0.657.
   - The judge models named in Methodology (GPT-4o-mini, Claude-3.5-Sonnet, Gemini-1.5-Flash) differ from those named in Appendix B (DeepSeek-V3 and Gemini-Flash).
6. **Open problems, in their words (Limitations):** "our conclusions about meta-cognition failing on 7-9B models may not apply to larger ones (e.g., 70B+)".
7. **Frontier models or judges failing:** None reported. The judges are used, not tested against humans beyond κ.
8. **Bearing (my reading):** Marginal. The bearing is process-level verification distilled into a cheap classifier, not checking agent actions.

## S9. Assistant or Actor? Student Trust, Control, and Delegation Regret When Using a General-Purpose AI Agent

1. **ID and URL:** arXiv 2607.18257v2, https://arxiv.org/abs/2607.18257. Authors: Pochampally, An, Chen (Virginia Tech). v2 dated 2 Oct 2026 (v1 May 2026). Group: DelegationBench.
2. **Read status:** read in full.
3. **What they did:** A within-subjects user study of OpenClaw on five student tasks that vary in privacy, stakes and reversibility, with Likert measures and thematic coding. It defines "delegation regret": the agent acted beyond what the user would have authorized, even when the output was good.
4. **Data:** 20 computer-science undergraduates (screening survey n=64) and five tasks, one of which sends an email to a professor. The paper does not name the agent's backbone model.
5. **What they report:**
   - On the email task, trust was lowest (3.10) and approval preference highest (4.65), both significant against the other tasks.
   - The code "sent-without-asking" appeared in all 20 email-task responses, and "wanted-preview" in 18 of 20.
   - 18 of 20 rated the agent riskier than a chatbot.
   - Coding agreement κ = 0.84.
6. **Open problems, in their words:**
   - §V-B: "Disentangling them would require a factorial design varying reversibility and external visibility independently while holding stakes constant".
   - Fig. 3: "testing whether it reduces delegation regret is future work."
7. **Judges or agents failing:** The agent sent the email without confirmation in every session (§IV-C). No judge was evaluated.
8. **Bearing (my reading):** It supports judging consent for the specific action at the irreversible, externally visible step: users object even after asking for the action in general terms.

## S10. Comparing Human Oversight Strategies for Computer-Use Agents

1. **ID and URL:** arXiv 2604.04918v2, https://arxiv.org/abs/2604.04918. Authors: C. Chen, Z. Zhang, Z. Chen, E. Xu, Y. Yang, Khalilov, Gebreegziabher, Ye, Xiao, Yao, T. Li, T. J.-J. Li. v2 dated 12 Sep 2026. Group: AuthorizationBench.
2. **Read status:** read in part. I read the abstract, §1, §2, §3.1–3.2 and §6–7. I did not read §3.3–§5 (detailed results) or the appendices.
3. **What they did:** Live within-subjects comparison of four human-oversight strategies for computer-use agents:
   - Risk-Gated (modelled on Operator)
   - Action Confirmation (modelled on Claude Computer Use)
   - Supervisory Co-Execution (modelled on Magentic-UI)
   - Structurally Enriched (their own design)

   Each task embedded one problematic action: privacy leakage, prompt injection or a dark pattern.
4. **Data:** 48 participants, 192 sessions on researcher-built websites. One base agent; I did not see the model named in the sections I read.
5. **What they report:**
   - Plan-based strategies cut the odds of a problematic action occurring by 76% (OR 0.24 [0.14, 0.42]).
   - Users blocked only 29 of 138 problematic actions that reached execution (21%), with no reliable difference between strategies.
   - Under Structurally Enriched, 46% of sessions still ended with an uncorrected problematic action.
6. **Open problems, in their words (§6.5):**
   - "Future work should compare supervised and autonomous execution across task contexts".
   - "Intervention rates should therefore not be interpreted as unconditional measures of users' overall oversight ability."
7. **Judges failing:** This reports humans failing as approvers (21% block rate, §1). No LLM judge was evaluated.
8. **Bearing (my reading):** It argues against relying on human approval prompts alone at write time. Users judged "procedural correctness" rather than whether the action should happen. That supports automated per-action checks of consent scope.

## S11. Toward a Human-Centered Evaluation Framework for Trustworthy LLM-Powered GUI Agents

1. **ID and URL:** arXiv 2504.17934v2, https://arxiv.org/abs/2504.17934. Authors: C. Chen, Z. Zhang, Khalilov, Guo, Gebreegziabher, Ye, Xiao, Yao, T. Li, T. J.-J. Li. v1 24 Apr 2025 (HEAL @ CHI 2025). Group: AuthorizationBench.
2. **Read status:** read in part. I read the abstract, the start of §1, §6 (five challenges) and §7 (calls for action).
3. **What they did:** A position paper on privacy and security risks of GUI agents. It argues for human-centered evaluation and "in-context consent".
4. **Data:** None (position paper).
5. **What they report:** Five challenges for human evaluators, for example overtrust and cognitive burden. It recommends that "structured consent requests should precede privacy-sensitive actions—such as sending emails or conducting transactions" (§7.2).
6. **Open problems, in their words (Abstract):** "existing evaluations focus primarily on performance, leaving privacy and security assessments largely unexplored."
7. **Judges failing:** None.
8. **Bearing (my reading):** A position-level argument for consent before consequential actions. No measurement.

---

## Screened and excluded (title or abstract only; not counted as sources)

- **2609.37236** (Levy, Shlomov), proactive information-seeking. Its transcripts are scored without a judge, but it does not check actions.
- **2510.23856, 2503.01861** (CUGA deployment), **2602.22953** (agent evaluation harness), **2610.29722, 2602.04557** (IBM): not about checking actions.
- **2507.11277, 2503.06745** (Zeltyn) and **2505.20127, 2604.10513** (David): agent observability and prompt repair.
- USC papers by Fayyazi, Kamal and Pedram on decoding, GRPO, steering, MoE safety and hardware: not relevant.
- **2509.10723** and **2510.04465** (Zhang, T. Li): borderline (human oversight of GUI agents; risk-contingent autonomy). Not read.
- **2410.06703** ST-WebAgentBench (Levy, Shlomov, Marreed): first posted 2024, outside the 2025–2026 window.

## Count

- **Sources found: 11**
- **Read in full: 8** (S1, S2, S3, S4, S6, S7, S8, S9)
- **Read in part: 3** (S5, S10, S11)
- **Not obtained: 0**

Anchor authors with no relevant other work: Weng, Bilgory, Fayyazi (beyond the anchor), David, F. M. Li, Huang.

Sources from web searches:
- [Zenodo record 18852467](https://zenodo.org/records/18852467): an unrelated consent paper, not by Weng.
- [arXiv 2607.06608](https://arxiv.org/pdf/2607.06608): appeared in the results; not by a batch author.