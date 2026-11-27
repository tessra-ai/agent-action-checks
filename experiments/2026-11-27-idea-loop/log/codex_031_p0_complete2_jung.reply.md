# Phase 0 corrected reading record

| ID | Title | Group | Read status | Lines paged through |
|---|---|---|---|---:|
| arXiv:2407.18370v1 | Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement | Selective judge cascades | Read in part | 1,714 of 1,714 |

The supplied `papers/` directory contained one file. The earlier record also listed a local *FrugalGPT* extract, but that file was absent from this workspace. The count covers the papers present in `papers/`.

## Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement

1. **Source.** Jaehun Jung, Faeze Brahman, and Yejin Choi. The arXiv v1 posting is dated 25 July 2024. The supplied text identifies itself as the ICLR 2025 conference edition. Group is selective judge cascades. [arXiv:2407.18370v1](https://arxiv.org/abs/2407.18370v1) · [ICLR 2025 paper](https://openreview.net/pdf/343ac9198e520ad1fd219f087dc8215761532172.pdf)
2. **Read status.** **Read in part.** I paged through lines 1–1,714, covering §§1–5, the references, and Appendices A–D. The last line is an unterminated form-feed, so `wc -l` reports 1,713 newline characters. The extract loses the Figure 2 mapping of bars and shading to confidence bins, the agreement curves and run envelopes in Figures 3–5 beyond values recoverable from the text and tables, and the annotation-interface screenshot in Appendix C.2, Figure 6. Figure 7’s guideline text is present. OpenReview’s browser verification prevented recovery of the missing visuals from the conference PDF.
3. **What they did.** The authors use fixed-sequence tests on human-labeled calibration data to set confidence thresholds that bound disagreement among accepted pairwise judgments, at a user-specified confidence level under the calibration assumptions. Their Simulated Annotators method pools preference probabilities from several few-shot prompts. The cascade starts with a cheaper judge, calibrates each later judge on cases rejected by earlier ones, and can abstain after the final judge.
4. **Data.** TL;DR provides pairwise summary preferences. ChatArena uses 5,200 real user–assistant comparison instances, Auto-J is a curated judge benchmark with a tie label, and the confidence comparison in §2.2 uses non-tied AlpacaEval and TL;DR pairs. The main cascade uses Mistral-7B-Instruct v0.2, GPT-3.5 Turbo, and GPT-4 Turbo. The main comparisons use 1,000 random calibration/test splits per benchmark, with calibration sets of 500 for TL;DR, 500 for ChatArena, and 392 for Auto-J. The human annotation study sampled 600 ChatArena pairs, qualified 21 annotators, and assigned 3–5 annotators per pair (§3.3 and Appendix C.2).
5. **Key results.** Success means the test split reached the target human agreement among accepted judgments. Coverage is the share of test instances receiving a verdict.

   | Benchmark and target | Coverage | Successful splits | Location |
   |---|---:|---:|---|
   | TL;DR, 90% | 55.7% | 908/1,000 | §3.1, Table 2 |
   | ChatArena, 85% | 63.2% | 910/1,000 | §3.2, Table 3 |
   | Auto-J, 80% | 42.6% | 902/1,000 | §3.2, Table 8 and Figure 5 |
   | ChatArena with disjoint evaluated models across calibration and test, 85% | 55.4% | 910/1,000 | §3.4, Table 5 |

   GPT-4 Turbo issued 17.5% of accepted ChatArena verdicts at the 85% target. The held-out-model experiment reached 85.2% empirical agreement. At an 80% ChatArena target, the stronger cascade reached 80.2% agreement at 77.6% coverage and 21.5% of the GPT-4-only API cost. The weaker cascade, using Mixtral-8×7B in place of GPT-4, reached 80.3% agreement at 68.3% coverage and 12.6% of GPT-4-only cost. The four-model cascade reached 80.4% agreement at 78.2% coverage and 19.2% of that cost (§3.6, Table 7). Human inter-annotator agreement averaged 81.5% on abstained cases and 90.2% on evaluated cases (§3.3, Table 4). On AlpacaEval, GPT-4 Turbo’s individual Simulated Annotators variant reduced expected calibration error from 0.217 to 0.095 and improved failure-prediction AUROC from 0.642 to 0.723 compared with predictive probability (§2.2, Table 1).

6. **Open in the authors’ words.** The conclusion calls for work to “extend our framework to absolute score-based evaluations” and proposes “applying our framework for verifying correctness of reasoning steps, such as for mathematical problem-solving” (§5, *Conclusion*). It also proposes integrating expert judges distilled from larger models.
7. **Judge failures and low scores on related tasks.** The experiments measure preference judgments over completed responses. Factual checking appears in the human annotation guidelines and individual examples. The paper gives no aggregate score for action, claim, or consent verification.

   | Location | Reported failure or low score |
   |---|---|
   | §2.2, Table 1 and Figure 2 | On AlpacaEval/TL;DR, GPT-4 Turbo’s baseline agreement was 72.4%/76.0%. Predictive-probability AUROC was 0.642/0.731 and verbalized-confidence AUROC was 0.550/0.548. Expected calibration error was 0.217/0.196 and 0.215/0.194, respectively. GPT-4 agreement across the annotator variants was 72.0–73.4%/77.9–78.8%. GPT-3.5 Turbo baseline agreement was 64.4%/66.7% and Mistral-7B baseline agreement was 61.8%/66.1%. Their verbalized-confidence AUROCs were 0.505/0.607 and 0.490/0.578, respectively. Mistral’s predictive-probability AUROC on AlpacaEval was 0.457. |
   | §3.1, Table 2 and Figure 3 | At the 90% TL;DR target, full-coverage GPT-4 succeeded in 0% of 1,000 splits. GPT-4 heuristic selection succeeded in 42.0% at 89.6% coverage. The heuristic cascade succeeded in 0% at 64.6% coverage. Point-estimate calibration succeeded in 54.7%, 79.0%, and 47.5% of splits for Mistral, GPT-3.5, and GPT-4, at coverage of 5.6%, 9.4%, and 57.7%, respectively. |
   | §3.2, Table 3 and Figure 4 | At the 85% ChatArena target, full-coverage GPT-4 succeeded in 0% of 1,000 splits. GPT-4 heuristic selection succeeded in 0.1% at 95.2% coverage, and the heuristic cascade in 0.3% at 79.7% coverage. Point-estimate calibration gave Mistral zero coverage. GPT-3.5 and GPT-4 succeeded in 57.2% and 54.4% of splits at 40.5% and 60.9% coverage. |
   | §3.2, Table 8 and Figure 5 | At the 80% Auto-J target, full-coverage GPT-4 reached 63.2% agreement and succeeded in 0% of 1,000 splits. GPT-4 heuristic selection succeeded in 2.4% at 72.0% coverage, and the heuristic cascade in 0.8% at 84.4% coverage. Point-estimate calibration succeeded in 54.3%, 52.1%, and 56.5% for Mistral, GPT-3.5, and GPT-4 at 12.1%, 27.9%, and 42.9% coverage, respectively. |
   | §3.5, Table 6 and §3.6, Table 7 | Full-coverage GPT-4 scored 77.8–78.5% across four simulation counts on ChatArena and reached the 85% target in 0% of splits for every count. The single GPT-4 baseline in Table 7 scored 77.8% and reached the 80% target in 13.9% of splits. |
   | Appendix B, Table 9 | Mistral-7B’s chain-of-thought variants used verdicts with 63.6% agreement on AlpacaEval and 66.9% on TL;DR. AUROC on those datasets was 0.478/0.520 for lexical similarity, 0.513/0.545 for semantic sets, 0.572/0.650 for semantic entropy, and 0.527/0.637 for averaged predictive probability. |
   | Appendix D | The cascade abstained on Summarization Example 1 and on Chat Assistant Examples 4 and 6, covering temperature records and programming jokes. Each had 0.75 human inter-annotator agreement. In Chat Assistant Example 1, Mistral preferred a Tesla response containing factual errors, and the human preference was unanimous (1.0 inter-annotator agreement). That example counted as preference agreement even though the preferred response contained errors. |

8. **Bearing on action checks.** The method provides a way to calibrate when a judge should issue a verdict, escalate, or abstain, with coverage and agreement measured separately against human labels for the decision being gated.

**Corrections to the earlier record.** The local inventory contains one extract, and the physical line count is 1,714 including the final form-feed. Appendix D gives three abstentions at 0.75 inter-annotator agreement, including the programming-joke example omitted earlier. The record also adds the four-model cost and coverage result and Mistral’s below-0.5 AlpacaEval predictive-probability AUROC.

**Count** — 1 source found · 0 read in full · 1 read in part · 0 not obtained.