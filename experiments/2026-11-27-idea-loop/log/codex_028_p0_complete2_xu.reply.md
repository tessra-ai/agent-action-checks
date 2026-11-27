# Phase 0 research record

| ID | Title | Group | Read status | Lines paged through |
|---|---|---|---|---:|
| 2510.20369v1 | Ask a Strong LLM Judge when Your Reward Model is Uncertain | Reward-model routing | Read in part, with all text read and Figure 1 plot details unavailable | 1,120 of 1,120 |

The supplied `papers/` directory contains one text file. The earlier record also lists *Decision Models vs. LLMs as Rubric Judges*, but its 5,619-line text file is absent from this workspace. I verified its versioned arXiv entry and excluded it from the count of papers supplied for this pass. [arXiv record for 2609.29769v3](https://arxiv.org/abs/2609.29769v3)

## Ask a Strong LLM Judge when Your Reward Model is Uncertain

1. **Source.** Zhenghao Xu, Qin Lu, Qingru Zhang, Liang Qiu, Ilgee Hong, Changlong Yu, Wenlin Yao, Yao Liu, Haoming Jiang, Lihong Li, Hyokun Yun, and Tuo Zhao. arXiv:2510.20369v1, 23 October 2025, NeurIPS 2025. Group is reward-model routing. [Versioned arXiv record](https://arxiv.org/abs/2510.20369v1) · [Paper](https://arxiv.org/pdf/2510.20369v1)

2. **Read status.** **Read in part under the figure rule.** I paged through lines 1–1,120 in 12 shell pages, covering §§1–6, acknowledgments, references, and Appendices A–C through §C.4. The unread material is the graphical detail of Figure 1 on PDF page 2. The text extraction preserves the axes and caption near lines 54–92 but loses the plotted point positions, marker sizes, shaded spreads, and bar heights. The caption and plot labels preserve the reported correlations and the direction of the uncertainty gap. Tables 2, 4, 6, 10, and 11 give the operating-point scores for Figures 2 and 3. [Paper, Figure 1 and experiment tables](https://arxiv.org/pdf/2510.20369v1)

3. **What they did.** The authors trained a pairwise preference model with spectral normalization and a Gaussian process output layer to estimate epistemic uncertainty. They routed comparisons above an uncertainty threshold to DeepSeek-R1 and compared this with random routing at the same call count on two reward benchmarks. In online reinforcement learning, they used the resulting pairwise reward differences to estimate leave-one-out policy-gradient advantages. [Paper, §§3–4](https://arxiv.org/pdf/2510.20369v1)

4. **Data and models.** Llama-3.1-8B-Instruct was the base for both the preference model and the downstream policy. HelpSteer2-Preference supplied 7,118 preference pairs, split into 6,766 training and 352 validation pairs. RewardBench supplied 2,985 pairs across Chat, Chat Hard, Safety, and Reasoning. RM-Bench supplied 11,943 comparisons from 1,327 prompts, with three chosen and three rejected responses per prompt across Chat, Math, Code, and Safety. Its Easy, Normal, and Hard splits vary the style relationship between the responses. Online training used 19,456 UltraFeedback prompts and four rollouts per prompt. GPT-4.1 judged Arena-Hard-v0.1 against GPT-4-0314. GPT-4 Turbo judged AlpacaEval 2.0 and MT-Bench. [Paper, §4.1 and Appendix C](https://arxiv.org/pdf/2510.20369v1)

5. **Key results.** The plain and uncertainty-equipped preference models scored 80.1% and 79.3% on the 352-pair validation set. With zero judge calls, the uncertainty-equipped model scored 87.3% on RewardBench and 68.0% on RM-Bench. DeepSeek-R1 at full coverage scored 92.3% and 88.1%, respectively. Call shares below follow the printed tables. [Paper, §4.2, Tables 1–5](https://arxiv.org/pdf/2510.20369v1)

   | Benchmark | Judge calls | Printed share | Uncertainty routing accuracy | Random routing accuracy |
   |---|---:|---:|---:|---:|
   | RewardBench | 58 | 1.9% | 88.0% | 87.2% |
   | RewardBench | 274 | 9.2% | 89.2% | 87.5% |
   | RewardBench | 719 | 24.1% | 90.6% | 88.2% |
   | RewardBench | 1,270 | 42.5% | 91.6% | 89.1% |
   | RM-Bench | 242 | 2.0% | 68.7% | 68.5% |
   | RM-Bench | 1,285 | 10.7% | 71.6% | 70.0% |
   | RM-Bench | 3,188 | 26.7% | 76.6% | 73.5% |
   | RM-Bench | 5,270 | 44.1% | 81.9% | 77.1% |

   At the highest partial call count, uncertainty and random routing took 609 and 541 seconds on RewardBench, and 3,007 and 2,615 seconds on RM-Bench. Full judging took 1,113 and 5,642 seconds, respectively. At the highest online routing setting, uncertainty routing used 21,363 calls and scored 29.8% on Arena-Hard, 26.45% on length-controlled AlpacaEval, and 7.71 on MT-Bench. The zero-call policy scored 28.1%, 25.40%, and 7.65. The corresponding random run used 20,474 calls and scored 28.5%, 25.98%, and 7.45. The two lower uncertainty-routing settings scored 7.65 and 7.63 on MT-Bench. [Paper, Tables 3, 5–6, and 10–11](https://arxiv.org/pdf/2510.20369v1)

6. **Open work in the authors’ words.**

   - “quantifying the hardness of the sample and the uncertainty of the LLM judge and enabling a hierarchical routing strategy” (§6, Conclusion). [Paper](https://arxiv.org/pdf/2510.20369v1)
   - “feeding these newly labeled high-uncertainty pairs back into the reward model for continued training” (§5, Connection to active learning). [Paper](https://arxiv.org/pdf/2510.20369v1)

   The authors also propose comparing costs at equal FLOPs, trying smaller generative judges and alternative uncertainty estimators, and escalating the most uncertain pairs to human annotators. Appendix C.4 proposes adjusting the routing threshold dynamically to stay within the judge’s request limit. [Paper, §6 and Appendix C.4](https://arxiv.org/pdf/2510.20369v1)

7. **Judge failures on related tasks.** The directly scored task is choosing between completed assistant responses. Appendix A’s judge rubric includes correctness, coherence, and safety. The paper reports no direct evaluation of tool actions or consent. [Paper, Appendix A and §4](https://arxiv.org/pdf/2510.20369v1)

   - **Reward-model failures (§1, Figure 1, §4.2 Tables 1 and 4, Appendix C.1 Table 8).** The paper cites Skywork-Reward-Llama-3.1-8B at 46.6% on RM-Bench Hard, below the 50% guessing baseline. Its own unrouted uncertainty-equipped model scored 44.9% on Hard, 59.5% on Math, 54.2% on Code, and 67.1% on Chat. The plain preference model scored 60.5% on Math, 55.1% on Code, and 67.0% on Chat. On RewardBench Chat Hard, the plain and uncertainty-equipped models scored 73.1% and 73.8%. Across the learning-rate runs shown in Table 8, RewardBench Chat Hard ranged from 70.1% to 73.8%, RM-Bench Math from 58.8% to 61.5%, and RM-Bench Code from 52.6% to 55.1%. Figure 1 reports Spearman correlations of −0.21 on RewardBench and −0.23 on RM-Bench between estimated uncertainty and correctness, with reported \(p < 10^{-29}\) and \(p < 10^{-136}\), respectively. [Paper](https://arxiv.org/pdf/2510.20369v1)
   - **DeepSeek-R1 on RewardBench (§4.2, Table 2).** At full coverage it scored 95.5% on Chat, 85.8% on Chat Hard, 91.1% on Safety, and 96.9% on Reasoning, with a reported 92.3% average across the benchmark’s 2,985 pairs. On Chat, the unrouted model reached 95.8% and the 1,270-call cascade reached 98.3%. That cascade also reached 97.0% on Reasoning. [Paper](https://arxiv.org/pdf/2510.20369v1)
   - **DeepSeek-R1 on RM-Bench (§1 and §4.2, Table 4).** At full coverage it scored 76.8% on Chat, 95.7% on Math, 87.8% on Code, and 92.0% on Safety. By difficulty it scored 94.0% on Easy, 91.3% on Normal, and 78.9% on Hard. The reported average was 88.1% across the benchmark’s 11,943 comparisons. The 5,270-call cascade reached 92.7% on Safety but still scored 65.3% on Hard, compared with 59.1% for matched random routing. At 242 calls, uncertainty routing scored 45.5% on Hard and random routing scored 45.6%. At 1,285 calls, both remained below 50% on Hard, at 49.2% and 48.0%. [Paper](https://arxiv.org/pdf/2510.20369v1)
   - **GPT-4.1 and GPT-4 Turbo (§4.3, Appendix C.3).** The reported win rates and ratings measure downstream policies. The paper gives no human-agreement rates or error counts for these evaluators. [Paper](https://arxiv.org/pdf/2510.20369v1)

8. **Bearing on action checks.** The study gives a way to test an escalation gate by comparing uncertainty-based selection with random selection at the same judge-call budget on labeled cases.

**Corrections and additions to the earlier record.** I verified that 5,270 of 11,943 rounds to 44.1%. The printed 10.7% for 1,285 calls rounds to 10.8% using the stated denominator. Figures 2 and 3 describe equal call counts, which Tables 2 and 4 support for the offline benchmarks. For the online runs, Tables 6, 10, and 11 show different realized call counts at each threshold, so the downstream comparisons are between runs at the same threshold. Appendix C.1 also clarifies that the implementation applies spectral normalization to the linear layer in the last decoder, with a separate Gaussian process output layer. [Paper, Figures 2–3, Tables 2, 4, 6, 10–11, and Appendix C.1](https://arxiv.org/pdf/2510.20369v1)

**Count for the supplied `papers/` directory:** 1 source found · 0 read in full · 1 read in part · 0 not obtained.