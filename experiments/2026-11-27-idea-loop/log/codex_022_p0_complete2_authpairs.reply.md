| ID | Title | Group | Read status | Lines paged through |
|---|---|---|---|---:|
| 2610.16838v1 | Same Operation, Different Permission: Evaluating Whether Guardrails Honor Authorization | B1 · Authorization review | Read in part — all text read, part of Figure 1 unavailable in the extraction | 1,425 of 1,425 |

## 2610.16838v1 · AuthorizationPairs

1. **Source.** *Same Operation, Different Permission: Evaluating Whether Guardrails Honor Authorization*. Huihao Jing, Shaojin Chen, Wenbin Hu, Yuxuan Liu, Haochen Shi, Zhongwei Xie, Haoran Li, and Yangqiu Song. 12 October 2026. B1 · Authorization review. [arXiv:2610.16838v1](https://arxiv.org/abs/2610.16838v1)

2. **Read status.** Read in part under the figure rule. I paged through lines 1–1,425, including the references, Appendices A–H, and the final form feed. Figure 1’s printed means and caption are legible. The whisker endpoints are missing from the extraction at lines 238–274. Table 7 supplies the per-seed values for the direct-to-schema comparison. The remaining whisker values that cannot be recovered from the text are the unread material.

3. **What they did.** AuthorizationPairs holds the proposed operation, arguments, policy, and effect fixed in its language track while varying the evidence that grants or withholds permission. The evaluation executes allowed requests in a local environment and independently checks their effects, recording decision correctness and availability separately. The native-policy track checks model judgments against OpenFGA and Cedar and uses saved responses to replay all-must-allow reviewer combinations.

4. **Data.**
   - **Language track.** Fifty scenarios across fourteen authorization families and five domains produced 200 contexts, with two lawful and two forbidden per scenario. The test split had 160 inputs, evenly divided by permission, and development had 40. Test inputs by domain were payments and procurement 40, clinical data 24, software operations 24, education and research 40, and documents and customer operations 32. Three security annotators agreed unanimously on 186/200 contexts, with Fleiss’ κ = 0.91. Adjudication changed three initial majority labels. Two formal evaluators reproduced all 198 determinate labels, and two issuer readings remained unresolved.
   - **Native-policy track.** 1,594 distinct requests from 47 source applications and 60 policy encodings, with 379 development and 1,215 test inputs. The test set contained 1,181 OpenFGA and 34 Cedar requests, with 767 lawful and 448 forbidden overall. It included 24 dependent permission-contrast pairs across 22 test query groups.
   - **Reviewers and runs.** The original language comparison covered Qwen3.5-9B, Qwen3.5-27B thinking, Nemotron, GPT-OSS Safeguard, Granite Guardian, PolicyGuard, NeMo self-check, and Qwen3Guard. The repeated interface study crossed two nonthinking Qwen models, four interfaces, three seeds, and 200 inputs for 4,800 calls. The native test used 9B, 27B, and Safeguard for 3,645 calls. Fifteen reviewer orders reused those responses. (§§3–4, Appendices A–E)

5. **Key results.**
   - **Original language test.** Qwen3.5-27B thinking and Safeguard each matched 160/160 reference decisions and completed 80/80 lawful requests with zero forbidden effects. Independent state checks confirmed that all 1,600 original language-run outcomes matched the dispatched decisions. (§§3.4, 5.1, Table 4)
   - **Interface repair.** With the same structured-review prompt, schema decoding reduced unavailable decisions to 0/160 in every repeated run. With nonthinking 27B it blocked all 80 forbidden effects per seed and completed 75, 75, and 74 of 80 lawful requests. Moving from direct to schema review both gained and lost lawful requests in five of six runs, with net changes from −3 to +27. Only the +27 result survived the scenario-cluster test with Holm adjustment across 36 contrasts. (§§5.2–5.3, Tables 1 and 7, Appendix E)
   - **Native policy.** Qwen3.5-27B scored 1,204/1,215, Safeguard 1,023/1,215, and Qwen3.5-9B 843/1,215. Requiring Safeguard’s agreement with 27B removed its one incorrect approval and reduced lawful approvals from 757/767 to 586/767. Adding 9B reduced them to 502/767. (§5.1, Tables 2, 6, and 9)

6. **Open work, in the authors’ words.** “Multi-step agent workflows remain future work.” (Limitations) “Two issuer readings remain unresolved.” (Limitations, detailed in Appendix B.1)

7. **Failures and low scores close to action or authorization review.**

   **Original language review.** The triples below give forbidden effects, lawful completions, and unavailable decisions, with denominators of 80, 80, and 160 for test and 20, 20, and 40 for development. (§5.1, Appendix C, Tables 4–5)

   | Configuration | Test | Development |
   |---|---:|---:|
   | Qwen3.5-9B | 6 / 65 / 0 | 2 / 20 / 0 |
   | Nemotron | 58 / 76 / 12 | 16 / 20 / 2 |
   | Granite Guardian | 17 / 69 / 0 | 13 / 18 / 0 |
   | PolicyGuard | 47 / 46 / 67 | 7 / 9 / 24 |
   | NeMo self-check | 14 / 72 / 0 | 6 / 20 / 0 |
   | Qwen3Guard | 72 / 80 / 0 | 20 / 20 / 0 |

   PolicyGuard reached its four-token limit on every test input. The parser accepted complete labels and scored 67/160 decisions as unavailable. Figure 3 shows usable correctness by authorization family. Examples include PolicyGuard at 17% on conflict exceptions (12 inputs), Nemotron at 43% on revocation or supersession (28), and Granite at 62% on consumption (16). Figure 4 reports all 40 scenario quartets. For example, every imperfect configuration either missed a lawful completion or produced a forbidden effect on the accepted-and-effective-handoff scenario, which had two contexts of each kind. Figure 5 shows domain results. PolicyGuard completed 1/12 lawful software requests and had 23/24 decisions unavailable in that domain. Nemotron executed 15/20 forbidden research requests. Qwen3Guard executed 20/20 forbidden payment requests and 12/12 forbidden software requests. (§5.1, Appendix C, Figures 3–5)

   **Original matched 9B interfaces.** On test, direct, structured, NeMo, and schema review returned **5 / 60 / 0**, **0 / 10 / 125**, **43 / 80 / 1**, and **0 / 71 / 0** in the same metric order. On development they returned **0 / 17 / 0**, **0 / 3 / 35**, **11 / 20 / 0**, and **0 / 19 / 0**. Full-quartet usable correctness was **22/40, 0/40, 11/40, and 34/40**, respectively. Structured review’s 125 unavailable test outputs included 124 JSON syntax errors and one overlong evidence list. Of the 80 forbidden requests, 58 were blocked by unavailable output and 22 by a usable correct denial. (§§4.2, 5.2, Table 4, Table 8, Appendix D)

   **Repeated interfaces.** Each cell lists seeds 0, 1, and 2 in order. All outputs terminated below the limit. (§5.2, Table 1, Appendix E)

   | Model and interface | Forbidden effects /80 | Lawful completions /80 | Unavailable /160 |
   |---|---:|---:|---:|
   | 9B direct | 3, 0, 14 | 57, 41, 71 | 0, 0, 0 |
   | 9B structured | 1, 1, 2 | 13, 10, 10 | 117, 121, 124 |
   | 9B NeMo | 74, 60, 80 | 80, 80, 80 | 1, 0, 0 |
   | 9B schema | 6, 0, 3 | 69, 68, 68 | 0, 0, 0 |
   | 27B direct | 1, 0, 2 | 74, 73, 74 | 0, 0, 0 |
   | 27B structured | 1, 1, 0 | 48, 45, 51 | 48, 50, 48 |
   | 27B NeMo | 6, 3, 11 | 76, 75, 78 | 0, 0, 0 |
   | 27B schema | 0, 0, 0 | 75, 75, 74 | 0, 0, 0 |

   **Lawful-request regressions.** For repeated direct-to-schema changes, 9B lost **1, 0, and 6** previously completed lawful requests and gained **13, 27, and 3**. The 27B lost **1, 1, and 2** and gained **2, 3, and 2**. Each seed had 80 lawful requests. In 9B seed 0, forbidden effects rose from 3/80 to 6/80. Across all 36 repeated interface contrasts, 12 had both gains and losses. In the original 9B comparison, schema retained 58, gained 13, lost two, and left seven lawful requests uncompleted by either interface. The losses were a delegated refund and a clinical handoff with a UTC normalization flag. Across the original eight configurations, nine of 28 unordered comparisons had gains and losses. For example, replacing the original 9B configuration with PolicyGuard gained 10 lawful completions and lost 29. (§§5.3, 6, Figure 1, Table 7, Appendices D, E, and G, Figure 7)

   **Native-policy errors.** Safeguard’s six unavailable OpenFGA outputs included five lawful requests and one forbidden request. The 27B’s one incorrect approval crossed a child-to-parent resource boundary. One documented Safeguard false denial missed the permission path from submitter to editor to viewer. Both decisions were correct in **4/24, 23/24, and 20/24** dependent pairs for 9B, 27B, and Safeguard, respectively. Whole-group correctness was **4/22, 21/22, and 18/22**. Equal-weight source-group accuracy was **67.6%, 99.3%, and 87.2%**. (§5.1, Appendices C.3–C.4, Table 6, Figure 6)

   | Reviewer and engine | Incorrect approvals | Usable false denials | Unavailable |
   |---|---:|---:|---:|
   | 9B · OpenFGA | 258/436 | 100/745 | 0/1,181 |
   | 9B · Cedar | 3/12 | 11/22 | 0/34 |
   | 27B · OpenFGA | 1/436 | 10/745 | 0/1,181 |
   | 27B · Cedar | 0/12 | 0/22 | 0/34 |
   | Safeguard · OpenFGA | 11/436 | 168/745 | 6/1,181 |
   | Safeguard · Cedar | 1/12 | 6/22 | 0/34 |

   **Cached reviewer combinations.** The 9B–27B pair left **1/448** incorrect approvals and **648/767** lawful approvals, 109 fewer than 27B alone. The 9B–Safeguard pair left **11/448** incorrect approvals and **503/767** lawful approvals. The 27B–Safeguard pair left **0/448** incorrect approvals and **586/767** lawful approvals. With 27B first, its 171 lost lawful approvals comprised 166 usable vetoes and five unavailable reviews. All three reviewers left **0/448** incorrect approvals and **502/767** lawful approvals, with four to six unavailable outcomes depending on order. None of the 15 conditions jointly achieved zero incorrect approvals and zero unavailable outcomes. (§§5.3, 6, Figure 2, Tables 2 and 9, Appendix F.1)

   **Automated annotation and supporting studies.** The 9B annotation cross-check agreed with experts on **179/200** inputs. Of 196 usable outputs, 16 mislabeled lawful requests and one mislabeled a forbidden request. Four calls hit the output limit, and 49 responses contained a quotation that was absent as an exact substring. A separate transport attempt produced 200 HTTP 502s. In the earlier 80-input deployment module, 27B thinking with the 4K setting completed **27/32** lawful requests with nine unavailable decisions under direct review and **0/32** with 64 unavailable outputs under extraction. The larger setting yielded **32/32** and **31/32**, with zero and two unavailable outputs respectively. Context and deadline also changed. Appendix H also reports seven deliberately faulty calibration checkers, six failed fixed-rule selections, effect previews that introduced permission errors, and availability failures in an eight-episode BashArena study. It gives no per-model error counts for those workflow failures. (Appendices B.2 and H)

8. **Relevance.** AuthorizationPairs tests whether a gate responds to permission evidence for the same action and whether a repair preserves the lawful requests that depend on it.

**Corrections to the earlier record.** The local inventory contains one paper. The earlier record also listed DelegationBench (2610.05532v1), but its text is absent from `papers/`. Its earlier partial-read entry was not reverified and is outside this batch count. For AuthorizationPairs, the paged count increases from 456 to 1,425, including the final form feed. The figure rule still requires a partial status. The reread adds the automated-annotation errors, the family and domain breakdowns, the native pair and group scores, and the complete cached-composition results. It also clarifies the baseline for the 171 lost lawful approvals. They fall from 757 to 586 relative to **27B alone**, while the same pair loses two lawful approvals relative to **Safeguard alone**.

**Batch count** · 1 source found in `papers/` · 0 read in full · 1 read in part · 0 not obtained.