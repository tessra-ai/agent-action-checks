# Phase 0 research map: batch B3 (the cascade papers prior_work.md lists as "cited but not read")

All four works were found and read in full. Three caveats apply:
- **FrugalGPT:** I read the arXiv v1 preprint. I could not get the TMLR 2024 camera-ready because OpenReview returned HTTP 403.
- **Rao and Callison-Burch:** I read v3. Its title differs from the one prior_work.md gives.
- **Jung et al.:** I read the ICLR 2025 proceedings version. The arXiv v1 is an earlier, shorter text, and I downloaded it but did not read it.

Every quote below was checked against the pdftotext output with a string match. One mismatch was a line-break artifact: the PDF splits "problem-solving" across a line.

Files are in `/home/user/agent-action-checks/experiments/2026-11-27-idea-loop/papers/side_a/`. Each folder holds `paper.pdf` and `paper.txt`:
- `rao_2609.29769v3/`
- `jung_iclr_proc/` (the arXiv v1 is in `jung_2407.18370v1/`)
- `xu_2510.20369v1/`
- `chen_2305.05176v1/`

## Table of sources

| ID | Title | Group | Read status |
|---|---|---|---|
| arXiv 2609.29769v3 | Decision Models vs. LLMs as Rubric Judges: Cheaper, Faster, and Wrong in the Same Places | B3: cascade / escalation prior work | Read in full (v3: main text and Appendices A–R) |
| ICLR 2025 (arXiv 2407.18370) | Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement | B3 | Read in full (ICLR 2025 proceedings PDF, 25 pp., including Appendices A–D) |
| arXiv 2510.20369v1 (NeurIPS 2025) | Ask a Strong LLM Judge when Your Reward Model is Uncertain | B3 | Read in full (arXiv v1, whose footer says NeurIPS 2025; Appendices A–C included) |
| arXiv 2305.05176v1 (TMLR 2024) | FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance | B3 | Read in full as the arXiv v1 preprint; TMLR version not obtained (OpenReview 403) |

---

## 1. Rao and Callison-Burch (2026b), "Decision Models vs. LLMs as Rubric Judges"

**1. ID, URL, title, authors, date, group**
- https://arxiv.org/abs/2609.29769v3
- Title on v3: "Decision Models vs. LLMs as Rubric Judges: Cheaper, Faster, and Wrong in the Same Places". prior_work.md calls it "JEV vs. LLMs as rubric judges…", which matches neither the arXiv API title nor the v3 PDF.
- Authors: Delip Rao and Chris Callison-Burch (University of Pennsylvania).
- Dates: v1 24 Sep 2026; v3 13 Oct 2026. I read v3 only.
- Group: B3.

**2. Read status.** Read in full: v3 main text, Limitations, and Appendices A–R.

**3. What they did.**
- Two decision models, Jev (jev-1.13.0) and Perplexity's Decider (pplx-decider-v1.1-27b, a fine-tune of Qwen3.8-27B), were compared with three flash-tier LLM judges: GPT-5.6 Luna, Gemini 3.8 Flash and DeepSeek V4.1 Flash. All judges received identical rubric criterion texts.
- The comparison was repeated in four conditions: per-criterion judging, whole-rubric judging, high reasoning effort, and higher-tier LLMs (Terra, Gemini 3.1 Pro, DeepSeek V4 Pro).
- They then replayed post-hoc cascades with the decision model first and an LLM judge as fallback, using oracle and cross-fitted thresholds. They also measured correlated ("repeated") errors against an independence baseline.

**4. Data.**
- 5,003 (unit, criterion) pairs on nine panels drawn from seven public benchmarks with human labels:
  - Binary panels: RiceChem (819 pairs) and HealthBench consensus criteria (406).
  - Ordinal panels: ELLIPSE (1,548), FED-Turn (600), FED-Dialogue (250), HelpSteer2 (360), LFQA (360), USR-TC (360), USR-PC (300). Source: Table A3.
- Ordinal panels are 10% or 20% samples, and all are English.
- No agent trajectories and no τ-bench.

**5. Key numbers.**
- **Accuracy versus the LLM judges (§1, §4.1, Table 2).** Jev Choice was compared with the LLM judges 27 times: 8 separated, 8 at parity, 11 inconclusive. It had 4 leads (3 on binary panels) and 4 deficits, all on ordinal panels. The Decider was separated in 13 of 27 (8 leads, 5 deficits).
- **Cost and speed.** LLM judges cost 16–325 times Jev and took 28–350 times as long. Against the Decider they cost 18–357 times and took 5.4–67.5 times as long (§1). Jev Choice cost $0.063 over all nine panels (§4.2, Table B1).
- **Correlated errors (§5.2).** On Jev's 84 most confident errors (12 per ordinal panel), 242 of 252 LLM verdicts (96.0%) repeated Jev's wrong answer; the independence baseline predicts 50.3%. On the Decider's confident errors the figure was 218 of 252 (86.5%) against 47.9%.
- **Confidence (§6.1).** Jev's confidence ranks its errors with AUROC 0.57–0.70 on six ordinal panels and 0.49 on ELLIPSE. On the binary panels, P(MET) has AUROC 0.80–0.86 and ECE 0.056–0.096.
- **Cascades (§6.2, Table 3).**
  - Cross-fitted Jev-first cascades gained at most 1.5 points over the best single judge (HealthBench), and trailed it on 6 of 9 panels by 0.1–7.3 points.
  - Oracle thresholds gained at most 2.0 points in the main runs and 2.7 in any flash-tier condition.
  - With higher-tier fallbacks the gain was at most 1.7 points over either tier's best single judge.
  - Decider-first cascades gained at most 1.7 points.
  - Cascades did save cost. On six panels, cross-fitted Jev-first cascades cost 16–48% of the best LLM judge for at most 1.8 points less accuracy (App. K, Table Q1).
- **Bound on cascade gains (App. K, Eq. K1).** A cascade can beat its fallback only on kept pairs where the first stage is right and the fallback is wrong.

**6. Open or unsolved, in their words.**
- "Two decision models are still too few to show what holds for the class, and the Decider's ELLIPSE result remains unexplained." (§7 Discussion)
- "the next decision model should be designed to get right what LLM judges get wrong, and vice versa." (§8 Conclusion)
- Also from Limitations: the judge configuration "does not measure the best obtainable LLM judge."

**7. LLM judges failing or scoring poorly.** None of these tasks involves agent actions. The closest are fact-checking criteria.
- **ELLIPSE exact accuracy (Table 1, §5.1).** Luna 14.1%, Gemini 29.8% and DeepSeek 15.0%, against a rater reference of 51.4%.
- **No-read baselines (§4.1, App. H).**
  - On HelpSteer2, the constant predictor (60.0%) beats each of Jev's five judges, including the three LLM judges (Luna 39.2%, Gemini 54.6%, DeepSeek 46.8%).
  - On LFQA, no judge differs significantly from the provenance-only baseline (68.1%).
- **Fact and correctness criteria (Table H1, App. H).** These are the closest to statement checking.
  - HelpSteer2 correctness: LLM judges reach QWK 0.18–0.30 with the label, against 0.49 for the Decider.
  - LFQA factuality: judges and raters part ways on the top level. The LLM judges named real false claims where raters gave "Entirely accurate" (Table H3).
  - USR-TC understandable: every judge was correct on at most 34.8% of 23 UNMET pairs.
- **Higher tier (App. P).** No higher-tier judge was the most accurate on any panel once Jev's framings and every LLM judge from the main, high-effort and higher-tier runs are counted together. Gemini 3.1 Pro was 1.8 points below Gemini 3.8 Flash, pooled. The higher-tier judges repeated 238 of 251 confident-error verdicts.
- **Juries (App. J).** The three-LLM median trails the most accurate matched judge by up to 12.8 points (ELLIPSE).
- **Physician reference (Apps. D and N).** On 50 HealthBench pairs, per-criterion judges are 3.2–14.3 points below it, and those intervals reach zero. Whole-rubric Luna is 62.7%, 24.6 points below, with an interval of −45.7 to −5.3.

**8. Bearing.** This is the most direct evidence that a Jev-first cascade with LLM fallbacks mainly saves cost and adds little accuracy, because the fallback errs where Jev errs. Appendix Q recommends measuring repeated errors against an independence baseline on the labelled pairs before trusting a cascade. That bears directly on the post's cascade, whose fallback is the same frontier pair that made the labels.

---

## 2. Jung, Brahman and Choi (2025), "Trust or Escalate"

**1. ID, URL, title, authors, date, group**
- ICLR 2025 proceedings: https://proceedings.iclr.cc/paper_files/paper/2025/file/08dabd5345b37fffcbe335bd578b15a0-Paper-Conference.pdf
- arXiv 2407.18370 (v1, 25 Jul 2024, the only arXiv version).
- Authors: Jaehun Jung, Faeze Brahman and Yejin Choi (University of Washington; Allen Institute for AI).
- Group: B3.

**2. Read status.** Read in full: the ICLR proceedings version, including Appendices A–D. The arXiv v1 is an earlier text that lacks the Conclusion's "Future research" sentence; I did not read it.

**3. What they did.**
- They propose selective evaluation: an LLM judge's pairwise verdict is trusted only when its confidence clears a threshold λ.
- λ is set by fixed-sequence testing with an exact binomial upper bound on a small human-labelled calibration set. This guarantees P(agree with human | not abstained) ≥ 1−α with probability ≥ 1−δ (Theorem 1).
- Confidence comes from "Simulated Annotators": the judge is prompted N times, each time with K-shot examples from a different annotator, and the predictions are ensembled.
- Cascaded Selective Evaluation escalates from Mistral-7B to GPT-3.5 to GPT-4-turbo, with a threshold calibrated per stage and the union bound extending the guarantee across stages (App. A.2).

**4. Data.**
- Pairwise preference evaluation on TL;DR summaries, ChatArena (a 5.2k set) and Auto-J.
- AlpacaEval and TL;DR were also used for the confidence-measure comparison.
- Calibration sets of 500 items (392 for Auto-J), δ=0.1, 1,000 random calibration/test splits.
- 600 ChatArena items were re-annotated by 3–5 Prolific workers (App. C.2).
- No agents.

**5. Key numbers.**
- **TL;DR at target 0.9 (Table 2).** Coverage 55.7%, guarantee success 90.8%. Judges used: Mistral 28.3%, GPT-3.5 28.2%, GPT-4 43.5%.
- **ChatArena at target 0.85 (Table 3).** Coverage 63.2%, success 91.0%, GPT-4 on 17.5% of evaluations.
- **ChatArena above 80% agreement (§1).** Coverage 79.1%, with 88.1% of those evaluated by cheaper models.
- **Auto-J at target 0.8 (Table 8).** Coverage 42.6%, success 90.2%.
- **Simulated Annotators (§2.2, Table 1).** Cut ECE by about 50% and raised AUROC about 13% for GPT-4.
- **Distribution shift with disjoint evaluated models (Table 5).** Guarantee success 90.7–100%.
- **Cascade without GPT-4 at target 0.8 (Table 7).** 80.3% agreement, 68.3% coverage, at 0.126 of GPT-4's cost.
- **What the judges abstain on (Table 4).** Human inter-annotator agreement is 0.815 on abstained items against 0.902 on evaluated ones.

**6. Open or unsolved, in their words.**
- "Future research should investigate the integration of recent 'expert' judges distilled from larger models, and extend our framework to absolute score-based evaluations." (§5 Conclusion)
- "applying our framework for verifying correctness of reasoning steps, such as for mathematical problem-solving, would be an interesting next step." (§5)

**7. LLM judges failing or scoring poorly.** All of these are on preference judging, not agent actions.
- **GPT-4 without abstention.** It reaches only 63.2% human agreement on Auto-J (§3.2, Fig. 5). On ChatArena it reaches 77.8% (Tables 6–7). The paper says "GPT-4 almost never achieves 80% human agreement" on that ChatArena subset (Abstract).
- **Overconfidence.** Standard confidence measures "consistently lead to over-confidence when used for preference evaluation" (§2.2). For GPT-4-turbo on AlpacaEval, predictive probability has ECE 0.217 and AUROC 0.642 (Table 1).
- **Heuristic threshold λ = 1−α with GPT-4.** Guarantee success is 42.0% on TL;DR, 0.1% on ChatArena and 2.4% on Auto-J (Tables 2, 3, 8).

**8. Bearing.** It provides the statistical machinery the post's cascade lacks: a calibrated escalation threshold with a finite-sample, high-probability bound on the error rate. It assumes i.i.d. calibration data with independent (human) reference labels, whereas the post's reference labels come from its own fallback models.

---

## 3. Xu et al. (2025), "Ask a Strong LLM Judge when Your Reward Model is Uncertain"

**1. ID, URL, title, authors, date, group**
- https://arxiv.org/abs/2510.20369v1 (23 Oct 2025). The footer reads "39th Conference on Neural Information Processing Systems (NeurIPS 2025)."
- Authors: Zhenghao Xu, Qin Lu, Qingru Zhang, Liang Qiu, Ilgee Hong, Changlong Yu, Wenlin Yao, Yao Liu, Haoming Jiang, Lihong Li, Hyokun Yun and Tuo Zhao (Georgia Tech; Amazon).
- Group: B3.

**2. Read status.** Read in full: arXiv v1, including Appendices A–C. The NeurIPS OpenReview PDF was not obtained (403), but v1 carries the NeurIPS 2025 footer.

**3. What they did.**
- They train a pairwise preference model with an SNGP head (spectral normalization plus a Gaussian-process layer). It returns a reward difference and an epistemic-uncertainty score from one forward pass.
- Pairs whose uncertainty exceeds a threshold go to DeepSeek-R1 as judge.
- The routed preferences build RLOO advantage estimates for online RLHF.
- The baseline is random routing with the same number of judge calls.

**4. Data.**
- Preference model: Llama-3.1-8B-Instruct trained on HelpSteer2-Preference (7,118 pairs).
- Evaluated on RewardBench (2,985 pairs) and RM-Bench (11,943 comparisons).
- RLHF on 19,456 UltraFeedback prompts, with policies scored on Arena-Hard v0.1, AlpacaEval 2.0 and MT-Bench.
- No agents.

**5. Key numbers.**
- **RewardBench (Table 2).** Routing 42.5% of pairs (1,270) by uncertainty gives 91.6% accuracy, against 89.1% for random routing, 87.3% with no routing and 92.3% for DeepSeek-R1 on everything. At 9.2% of calls: 89.2% against 87.5% for random.
- **RM-Bench (Table 4).** Routing 44.1% gives 81.9%, against 77.1% for random, 68.0% with no routing and 88.1% for R1.
- **Downstream RLHF (Tables 6, 10, 11).** At 18.3% of calls, Arena-Hard win rate is 29.8% (random routing 28.5%, no routing 28.1%). AlpacaEval 2.0 length-controlled win rate is 26.45% (random 25.98%, no routing 25.40%).
- **Time (Tables 3, 5).** Uncertainty-routed calls take longer than random ones at equal call counts: 609 s against 541 s on RewardBench at 42.5%.

**6. Open or unsolved, in their words.**
- "a future analysis using iso-flops could provide a more fine-grained measure of computational cost" (§6 Conclusion)
- "Another future direction could be quantifying the hardness of the sample and the uncertainty of the LLM judge and enabling a hierarchical routing strategy" (§6)

**7. LLM judges failing or scoring poorly.**
- The paper treats the judge as reliable, "assuming it can produce reliable feedback on the comparison." (§3.2)
- DeepSeek-R1 alone is imperfect on RM-Bench: 76.8% on chat and 78.9% on the hard subset (Table 4). On RewardBench chat it scores 95.5%, below the 98.3% that 42.5% routing reaches (Table 2).
- The weak result quoted in §1 is for a reward model, not an LLM judge: Skywork-Reward-Llama-3.1-8B reaches 46.6% on RM-Bench hard.
- Nothing is close to agent actions.

**8. Bearing.** It routes on a distance-aware (epistemic) uncertainty from a trained scorer rather than on label probability. It shows uncertainty routing beats random routing at equal judge calls, but it does not test whether the strong judge's errors correlate with the scorer's.

---

## 4. Chen, Zaharia and Zou, "FrugalGPT" (TMLR 2024)

**1. ID, URL, title, authors, date, group**
- https://arxiv.org/abs/2305.05176v1 (9 May 2023; the arXiv API shows no later version). The TMLR version is OpenReview cSimKw5p6R, "Accepted by TMLR"; I could not obtain it.
- Authors: Lingjiao Chen, Matei Zaharia and James Zou (Stanford).
- Group: B3.

**2. Read status.** Read in full as the arXiv v1 preprint: all five sections and references. The TMLR camera-ready was not obtained (OpenReview returned 403), and it may differ.

**3. What they did.**
- They survey three cost-reduction strategies: prompt adaptation, LLM approximation (cache, fine-tuning) and LLM cascade.
- FrugalGPT is a learned cascade of up to three LLM APIs. A DistilBERT scoring function rates each answer's reliability.
- The API list and per-stage thresholds are chosen by constrained optimization under a budget.

**4. Data.**
- 12 commercial LLM APIs from 5 providers.
- HEADLINES (financial news, 10,000), OVERRULING (law, 2,400) and COQA (reading comprehension, 7,982), each split randomly into train and test.
- No agents.

**5. Key numbers.**
- **Matching the best single LLM (Table 3).**
  - HEADLINES: matches GPT-4 at $0.6 against $33.1 (98.3% saving).
  - OVERRULING: 73.3% saving against GPT-4.
  - COQA: 59.2% saving against GPT-3.
- **HEADLINES case study at a $6.5 budget (Fig. 3).** Accuracy 0.872 against GPT-4's 0.857, at 80% lower cost.
- **Same-cost accuracy gain.** The abstract says "up to 4%"; the Fig. 5 caption says "up to 5%".
- **Complementarity (Fig. 4).** On about 6% of HEADLINES, GPT-4 is wrong while a cheap model (GPT-J, J1-L or GPT-C) is right. On 13% of COQA, GPT-4 is wrong while GPT-3 is right.

**6. Open or unsolved, in their words.**
- "Identifying how to avoid such cases remains an open problem." (§4, on cases where every model in the chain agrees but the cascade still queries all of them)
- "utilizing LLMs in risk-critical applications necessitates the careful quantification of uncertainty in LLM-generated outputs." (§5)
- §5 also notes that the cascade needs labelled examples, and "the training examples should be from the same or similar distribution as the test examples."

**7. LLM judges failing or scoring poorly.** This is not a judging paper.
- GPT-4 makes errors that cheaper models do not: about 6% of HEADLINES and 13% of COQA (Fig. 4), with worked examples in Fig. 5.
- Nothing is close to checking agent actions, statements or consent.

**8. Bearing.** It is the origin of the learned cheap-first LLM cascade with a separate scorer and labelled, in-distribution threshold fitting, which the decision-model cascade inherits. Its gains rest on cheap and expensive models erring in different places, the condition that Rao and Callison-Burch find unmet for Jev.

---

**Count:**
- Sources found: 4.
- Read in full: 4 (FrugalGPT as arXiv v1 only; Jung as the ICLR 2025 version; Rao as v3).
- Read in part: 0.
- Not obtained: 0 sources. Two venue versions were not obtained: FrugalGPT's TMLR camera-ready and Xu's NeurIPS OpenReview PDF (both returned 403).