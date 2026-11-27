# Phase 0 research map

| ID | Title | Group | Read status | Lines paged through in shell |
|---|---|---|---|---:|
| [2609.29769v3](https://arxiv.org/abs/2609.29769v3) | Decision Models vs. LLMs as Rubric Judges: Cheaper, Faster, and Wrong in the Same Places | Decision models and rubric judging | Read in part | 5,619 of 5,619 |
| [2510.20369v1](https://arxiv.org/abs/2510.20369v1) | Ask a Strong LLM Judge when Your Reward Model is Uncertain | Reward-model routing | Read in part | 1,120 of 1,120 |

The shell emitted every line of both files. The read statuses reflect what I could review, including the figures. *Trust or Escalate* and *FrugalGPT* appear in `earlier_record.md` but have no files in `papers/`. They are outside the count for this pass.

## Decision Models vs. LLMs as Rubric Judges

1. **Source.** Delip Rao and Chris Callison-Burch. *Decision Models vs. LLMs as Rubric Judges: Cheaper, Faster, and Wrong in the Same Places*. arXiv:2609.29769v3, dated 13 October 2026. Group is decision models and rubric judging. [Versioned record](https://arxiv.org/abs/2609.29769v3) · [Full text](https://arxiv.org/pdf/2609.29769v3)

2. **Read status.** **Read in part.** I reviewed the main text, Limitations, references, Appendix A, and the opening of Appendix B in lines 1–1,200. I reviewed selected passages in later appendices. The portions of lines 1,201–5,619 I did not review line by line are 1,201–1,590, 1,710–2,400, 2,433–2,606, 2,648–2,847, 2,921–3,767, 3,829–4,264, 4,293–4,299, 4,366–4,663, 4,726–4,824, 4,866–5,324, and 5,364–5,619. I could not verify plot-only details lost in extraction, including the individual band values in Figure D1. The failure inventory in item 7 is therefore partial.

3. **What they did.** The authors evaluated Jev and Decider v1.1 against three flash-tier LLM judges that scored the same criterion texts, either one criterion at a time or a whole rubric at once. They also tested reasoning effort and higher-tier judges, then replayed confidence-based cascades and median juries on recorded verdicts.

4. **Data.** Nine panels from seven benchmarks, with 5,003 criterion–submission pairs per matched judge before exclusions. The panels were RiceChem chemistry answers (819 pairs), HealthBench chatbot replies (406), ELLIPSE learner essays (1,548), FED-Turn (600), FED-Dialogue (250), HelpSteer2 assistant replies (360), LFQA answers to ELI5 questions (360), USR Topical-Chat (360), and USR PersonaChat (300). The flash judges were GPT-5.6 Luna, Gemini 3.8 Flash, and DeepSeek V4.1 Flash. The higher-tier judges were GPT-5.6 Terra, Gemini 3.1 Pro Preview, and DeepSeek V4 Pro. Appendix A reports 200 HealthBench completions from 196 conversations and 258 ELLIPSE essays.

5. **Key results.** Across the two flash-tier judging modes, the LLM judges cost 16–357 times as much and took approximately 5–350 times as long as the decision models. Each decision model trailed the LLM judges significantly in at most 6 of 27 comparisons per mode. In the main per-criterion runs, the largest cross-fitted gains over the best single judge were 1.5 percentage points for Jev-first on HealthBench and 1.2 for Decider-first on LFQA. Those cascades trailed that baseline on six and five of nine panels, respectively. Across flash-tier conditions, the largest oracle gains were 2.7 points for Jev-first and 1.7 for Decider-first. With higher-tier fallbacks, the largest oracle gains over the best single judge available in either tier were 1.7 and 1.4 points, respectively. Jev-first gained 3.7 points on HelpSteer2 against the higher-tier condition’s own best single judge. In the main runs, cross-fitted cascades matching the best LLM judge cost less than half as much on seven of nine panels with Jev first and six of nine with Decider first. §§4–6, Tables 2–3 and Appendix P.

6. **Open in the authors’ words.**
   - “the Decider’s ELLIPSE result remains unexplained.” — §7, Discussion.
   - “the next decision model should be designed to get right what LLM judges get wrong, and vice versa.” — §8, Conclusion.

7. **Judge failures on related tasks.** The papers’ closest tasks are checks on completed answers and dialogue. The following accuracy triples are in vendor order, OpenAI / Google / DeepSeek. Table 1 uses exact accuracy on ordinal criteria and verdict accuracy on binary panels. Table N2 uses pairs scored in both modes and includes embedded binary criteria. Table P2 uses the Table 1 accuracy convention.

   | Panel | Main flash, per criterion (§3.4, Table 1) | Flash, whole rubric (Appendix N, Table N2) | Higher tier, per criterion (Appendix P, Table P2) |
   |---|---:|---:|---:|
   | RiceChem | 77.8 / 76.1 / 79.2% | 76.9 / 76.8 / 81.2% | 79.4 / 77.4 / 79.7% |
   | HealthBench | 70.4 / 79.6 / 76.4% | 70.9 / 80.0 / 76.5% | 71.4 / 79.6 / 77.3% |
   | ELLIPSE | 14.1 / 29.8 / 15.0% | 20.0 / 35.9 / 13.5% | 19.6 / 27.6 / 22.6% |
   | FED-Turn | 57.7 / 60.6 / 59.5% | 65.5 / 65.7 / 62.4% | 61.1 / 57.0 / 60.8% |
   | FED-Dialogue | 46.7 / 56.9 / 46.9% | 51.5 / 57.9 / 53.0% | 43.7 / 51.9 / 53.1% |
   | HelpSteer2 | 39.2 / 54.6 / 46.8% | 39.2 / 50.1 / 49.3% | 43.3 / 48.9 / 46.4% |
   | LFQA | 71.6 / 67.4 / 65.0% | 66.3 / 66.2 / 67.8% | 68.2 / 67.5 / 68.3% |
   | USR Topical-Chat | 62.5 / 65.6 / 58.8% | 67.2 / 70.7 / 69.9% | 63.4 / 58.1 / 62.0% |
   | USR PersonaChat | 60.6 / 60.6 / 57.8% | 71.3 / 72.0 / 69.3% | 54.4 / 60.0 / 58.9% |

   - **Weak baselines and rating gaps.** In §4.1, all three main-run LLM judges were below the 60.0% HelpSteer2 constant predictor. No tested judge differed significantly from LFQA’s 68.1% provenance-only predictor on exact accuracy. In §5.1, every matched judge fell below the rater reference on ELLIPSE, FED-Dialogue, and USR PersonaChat. On ELLIPSE, 36.3% of labels were levels 4–5, while none of the five judges in Jev’s analysis assigned those levels to more than 4.2% of pairs. Appendix H, Table H5 reports 4.0% exact accuracy for each flash judge on FED-Dialogue depth versus a 58.4% rater reference, 1.6% for Luna on ELLIPSE grammar versus 50.4% for the reference, HelpSteer2 correctness weighted κ of 0.18–0.30, and UNMET verdicts from each LLM judge on 12 or 13 of 18 USR Topical-Chat cases where the context provided no fact.
   - **HealthBench and unusable outputs.** Appendix D reports that, on 36 non-English criterion–reply pairs, Luna, Gemini, and DeepSeek scored 7.2, 11.1, and 7.6 points lower than on English pairs. The standard error of each non-English accuracy was at least 6.9 points. Appendix A reports six empty DeepSeek outputs on ordinal panels, excluded from ordinal metrics, and three on binary panels, scored as UNMET. A Luna repeat spot check agreed on 71 of 82 pairs.
   - **Correlated errors.** In §5.2 and Appendix J, the flash judges repeated 242 of 252 verdicts on Jev’s 84 most confident sampled errors, or 96.0% versus 50.3% expected under the independence baseline. The per-judge counts were 81, 80, and 81 of 84. They repeated 218 of 252 verdicts on the corresponding Decider sample, or 86.5% versus 47.9%. All 36 flash verdicts on Decider’s 12 ELLIPSE errors were wrong, 16 repeated the exact answer, and 20 were further below the label. On 12 sampled HealthBench errors per decision model, the flash judges repeated 32 of 36 Jev verdicts and 16 of 36 Decider verdicts. In §6.1, across all errors in Jev’s highest-confidence band on each ordinal panel, LLM repeat rates were 80.5–92.8%, against 33.6–63.7% expected.
   - **Whole-rubric, high-effort, and higher-tier repeats.** Table 2 reports Jev repeat rates of 96.8%, 97.2%, and 94.8% in these three conditions, against 50.7%, 51.2%, and 52.0% expected. The corresponding Decider figures were 88.1%, 86.9%, and 79.8%, against 48.9%, 47.3%, and 47.8%. Appendix P gives 238 of 251 higher-tier verdicts repeating Jev’s errors. In Appendix O, pooled accuracy for each flash judge moved by at most 0.5 points at high effort. Luna’s paired LFQA result fell from 71.5% to 68.4%. Appendix P reports that Gemini 3.1 Pro lost accuracy to its flash sibling on ELLIPSE, FED-Turn, FED-Dialogue, and HelpSteer2. Only Terra’s and DeepSeek V4 Pro’s ELLIPSE improvements over their flash siblings survived correction across all three tests.
   - **Juries.** Appendix J, Table J2 reports that the four matched judges in Jev’s analysis all missed 64.0% of jointly scored ordinal pairs on ELLIPSE. On the other six ordinal panels this ranged from 17.2% to 31.5%. The three-LLM median trailed the best matched judge by 12.8 points on ELLIPSE and 8.0 on HelpSteer2, with 95% intervals below zero. In §6.2, no condition’s median jury had a 95% interval entirely above zero relative to the most accurate matched judge.

8. **Bearing on action checks.** A confidence-based gate can save money while preserving errors shared by both stages. The paper measures that failure mode on rubric grading of completed outputs.

**Corrections to the earlier record.** The design quote comes from §8, Conclusion. §7 is Discussion. The cascade record now states both baselines for the higher-tier experiment. The 1.7-point maximum uses the best single judge from either tier, and the 3.7-point HelpSteer2 result uses the higher-tier condition’s own best single judge. I also added the three failed binary DeepSeek calls that the paper counted as UNMET, an exception to its ordinary exclusions.

## Ask a Strong LLM Judge when Your Reward Model is Uncertain

1. **Source.** Zhenghao Xu, Qin Lu, Qingru Zhang, Liang Qiu, Ilgee Hong, Changlong Yu, Wenlin Yao, Yao Liu, Haoming Jiang, Lihong Li, Hyokun Yun, and Tuo Zhao. *Ask a Strong LLM Judge when Your Reward Model is Uncertain*. arXiv:2510.20369v1, dated 23 October 2025, NeurIPS 2025. Group is reward-model routing. [Versioned record](https://arxiv.org/abs/2510.20369v1) · [Full text](https://arxiv.org/pdf/2510.20369v1)

2. **Read status.** **Read in part under the figure rule.** I reviewed lines 1–1,120, including the references and Appendices A–C. Figure 1’s caption and main conclusions are readable, but its marker coordinates and spread are lost in the extracted figure near lines 54–92. I could not verify those graphical details. Tables 2, 4, 6, 10, and 11 supply the operating-point results plotted in Figures 2 and 3.

3. **What they did.** The authors trained a pairwise preference model with a spectral-normalized neural Gaussian process head and used estimated epistemic uncertainty to select response pairs for DeepSeek-R1. They compared uncertainty and random routing at matched call counts on two reward benchmarks, then used the resulting preferences to compute leave-one-out policy-gradient advantages during online reinforcement learning.

4. **Data.** Llama-3.1-8B-Instruct was the base for the preference model and the downstream policy. HelpSteer2-Preference supplied 7,118 pairs, with 6,766 for training and 352 for validation. RewardBench used 2,985 pairs across Chat, Chat Hard, Safety, and Reasoning. RM-Bench used 11,943 comparisons from 1,327 prompts across Chat, Math, Code, and Safety, with style variations at three difficulty levels. Online training used 19,456 UltraFeedback prompts and four rollouts per prompt. Evaluation used Arena-Hard-v0.1 with GPT-4.1, and AlpacaEval 2.0 and MT-Bench with GPT-4 Turbo. §4 and Appendix C.

5. **Key results.** The plain and uncertainty-equipped preference models scored 80.1% and 79.3% on the 352-pair validation set. The uncertainty-equipped model’s benchmark results were as follows. Percentages in the call-share column are the paper’s printed values. §4, Tables 1–5.

   | Benchmark | Judge calls | Reported call share | Uncertainty routing | Random routing |
   |---|---:|---:|---:|---:|
   | RewardBench | 58 | 1.9% | 88.0% | 87.2% |
   | RewardBench | 274 | 9.2% | 89.2% | 87.5% |
   | RewardBench | 719 | 24.1% | 90.6% | 88.2% |
   | RewardBench | 1,270 | 42.5% | 91.6% | 89.1% |
   | RM-Bench | 242 | 2.0% | 68.7% | 68.5% |
   | RM-Bench | 1,285 | 10.7% | 71.6% | 70.0% |
   | RM-Bench | 3,188 | 26.7% | 76.6% | 73.5% |
   | RM-Bench | 5,270 | 44.1% | 81.9% | 77.1% |

   With zero calls, the scores were 87.3% and 68.0%, respectively. DeepSeek-R1 throughout scored 92.3% and 88.1%. At the highest partial call count, uncertainty routing took 609 seconds versus 541 for random routing on RewardBench, and 3,007 versus 2,615 seconds on RM-Bench. Full judging took 1,113 and 5,642 seconds. Online, 21,363 uncertainty-routed comparisons gave a 29.8% Arena-Hard win rate, 26.45% length-controlled AlpacaEval win rate, and 7.71 MT-Bench average, versus 28.1%, 25.40%, and 7.65 with zero calls. The corresponding random run used 20,474 calls and scored 28.5%, 25.98%, and 7.45. Some uncertainty-routed runs tied or fell below the no-routing policy on MT-Bench. §4, Tables 3, 5–6 and Appendix C.

6. **Open in the authors’ words.** “quantifying the hardness of the sample and the uncertainty of the LLM judge and enabling a hierarchical routing strategy” — §6, Conclusion. The same section proposes measuring cost at equal FLOPs, testing smaller generative judges and alternative uncertainty estimators, and sending the most uncertain comparisons to human annotators. §5 proposes feeding the new labels back into reward-model training.

7. **Judge failures on related tasks.**
   - **§1 and Figure 1, reward models.** The paper cites Skywork-Reward-Llama-3.1-8B at 46.6% on RM-Bench Hard, against 50% from guessing. Its own unrouted preference model scored 44.9% on that split in Table 4. Figure 1 reports negative correlations between preference-model accuracy and uncertainty on RewardBench and RM-Bench, −0.21 and −0.23.
   - **§4.2, Table 2, DeepSeek-R1.** Full-coverage accuracy was 95.5% on Chat, 85.8% on Chat Hard, 91.1% on Safety, and 96.9% on Reasoning, with a reported average of 92.3% across 2,985 pairs. The unrouted uncertainty-equipped model scored 95.8% on ordinary Chat. The 1,270-call cascade scored 98.3% on Chat and 97.0% on Reasoning.
   - **§4.2, Table 4, DeepSeek-R1.** Full-coverage accuracy was 76.8% on Chat, 95.7% on Math, 87.8% on Code, and 92.0% on Safety. By difficulty it scored 94.0% Easy, 91.3% Normal, and 78.9% Hard. Overall accuracy was 88.1% over 11,943 comparisons. The 5,270-call cascade scored 92.7% on Safety. The Introduction also gives DeepSeek-R1’s 78.9% Hard result.
   - **§4.3 and Appendix C.3, downstream judges.** The GPT-4.1 and GPT-4 Turbo numbers are scores assigned to policies. The paper supplies no human-agreement measurements for those judges. Its direct judge accuracy results concern pairwise preferences over completed responses.

8. **Bearing on action checks.** The benchmark experiment provides a matched-call test for whether uncertainty routing beats random escalation. A gate for actions or consent would need its own labeled evaluation.

**Corrections to the earlier record.** The paper prints 5,270 calls as 44.1%, but 5,270 divided by its stated 11,943 comparisons is about 44.13%, which rounds to 44.1%. The discrepancy is at **1,285 calls**, where Table 4 prints 10.7% and the stated denominator gives about 10.76%, or **10.8%** to one decimal place. The earlier record’s 44.1% was correct. I also clarified that the benchmark comparisons match call counts exactly, while the reported online training runs have different realized call counts.

**Count for `papers/`** — 2 sources found, 0 read in full, 2 read in part, 0 not obtained.