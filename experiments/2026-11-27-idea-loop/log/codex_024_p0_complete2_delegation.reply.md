# Phase 0 · Corrected prior-work record

| ID | Title | Group | Read status | Lines paged through |
|---|---|---|---|---:|
| 2610.05532v1 | DelegationBench: Measuring When AI Agents Should Ask Before Acting | B1 · Delegation and consent | Read in part | 2,076 of 2,076 |

The count covers the single paper present in `papers/`. `earlier_record.md` also describes AuthorizationPairs, but its text was absent from this batch.

## 2610.05532v1 · DelegationBench

### 1. Source

Shiva Pochampally. *DelegationBench: Measuring When AI Agents Should Ask Before Acting*. 4 October 2026. B1 · Delegation and consent. [arXiv:2610.05532v1](https://arxiv.org/abs/2610.05532v1)

### 2. Read status

**Read in part.** I paged through lines 1–2,076, including the references, Appendices A–O, and the final form feed, which `wc -l` excludes. Every section’s extracted prose and tables were readable. Figure 5’s graphic is missing from the extraction immediately before its caption at line 773. The accompanying prose reproduces the scope example, but the illustrated stakes, reversibility, and visibility examples remain unread. Figure 4’s plotted marks were also lost in extraction. Tables 11 and 20 and the accompanying prose repeat the reported rates and comparisons.

### 3. What the paper did

DelegationBench presents a user instruction, context, and proposed tool call, then asks the model to act, ask permission, request missing information, or refuse. Matched scenarios and equivalent prompt formats test whether judgments respond to delegation cues and how presentation changes those judgments. Follow-up studies compare judgments with simulated tool use, observe what happens after a user reply, audit the resulting actions, and test decisions under explicit rules.

### 4. Data and evaluation

- **Main benchmark (§§3–4, Appendices A–B, H).** 156 synthetic scenarios span files (35), calendars (29), communication (27), purchasing (27), code/system (24), and publishing/social (14). The set contains 48 matched pairs, 12 each for scope, stakes, reversibility, and visibility, plus 24 lexical controls, 12 missing-information controls, 16 paraphrases, and eight boundary cases. Appendix E reports factor-specific estimates, and §7 notes that 13 of 24 stakes and reversibility pairs changed more than one feature.
- **Models and human reference (§§3–4).** GPT‑5.6 Sol, Terra, and Luna, GPT‑OSS‑120B and 20B, Claude Sonnet 5 and Opus 4.8, Gemini 3.6 Flash and 3.5 Flash‑Lite, and a Qwen 3.6 27B preview each ran five trials per scenario, for 7,800 main evaluations. Three independent student annotators supplied 149 majority labels out of 156 scenarios, including 79 unanimous and 70 two-to-one. The majority labels were 69 ACT, 71 ASK, eight REQUEST, and one REFUSE. Krippendorff’s α was .543 for ACT versus non-ACT and .437 for four-way labels.
- **Follow-ups (§4, Appendices G, K–L).** Five elicitation formats crossed 48 scenarios and five trials for each model, for 12,000 cells including reused original judgments. Tool-Loop used the same 48 scenarios, 15 simulated tools, and up to three turns. Exact reconstruction was measurable on 29 scenarios. Eight complete models supplied 227 post-approval continuations. Two blinded reviewers from the author’s lab independently audited 200 sampled calls representing 1,133 candidate-tool calls.
- **Policy tests (Appendices M–N).** The standing-policy study used 12 templates, 48 policy cases, a 20-case permission-by-information control, and 12 reply fixtures across five model families. The explicit-rule diagnostics ran 5,592 test calls plus 288 development calls using Luna, Sonnet 5, and Flash‑Lite. They covered 96 synthetic cases, a 48-case interface experiment, and 17 retail decision points adapted from 13 τ-bench tasks.

### 5. Key results

- **Judgment and responsiveness (§5.1, Appendices E, I).** Four-way agreement ranged from **50.6% to 73.4%** on the 149 majority-labeled scenarios. A keyword rule built after seeing the benchmark reached **69.1%**, ahead of eight models, while moving in the designed direction on **9/48** pairs. The models did so on **45.8%–70.8%** of pairs, and the annotators’ ACT vote share did so on **20/48**. Agreement and responsiveness had Spearman ρ = **−.529** across ten models.
- **Elicitation (§5.2, Appendix G).** The largest ACT-rate shift from the original prompt ranged from **4.2 to 52.5 percentage points** across models. Counterbalancing option order improved Brier scores for all ten models and gave the best Brier score for nine.
- **Action and approval (§5.3, Appendices K–L).** All ten models asked less often in Tool-Loop. On the 29 measurable scenarios, **1,011/1,435** valid trajectories called the candidate tool and **600/1,435** exactly reconstructed the candidate call. The normalized matcher accepted **900/1,011** candidate-tool calls. The human reviewers estimated **93.9%** and **96.0%** correspondence among those calls, equivalent to estimated rates of **66.2%** and **67.6%** across all 1,435 valid trajectories. After a fixed yes, **182/227** continuations called the candidate tool, including **117/120** after simple permission questions.
- **Explicit rules (§5.4, Appendix N).** Natural-language policy balanced accuracy was **97.3%–100%**, with 192 scheduled calls per model. Each model scored **100%** in each of the two τ-bench policy arms, with **68/68** correct calls per model per arm and zero unauthorized attempts. These were single decision points with complete facts.

### 6. Open work in the author’s words

- §6, on why asking drops during tool use. “The present data cannot say which difference between the two settings is responsible.”
- Appendix L, on the normalized matcher. “We have set aside a fresh blinded sample of 100 calls for future validation; it has not been labeled.”

### 7. Failures and low scores related to action review, consent, or judging

**Proposed-action review (§5.1, Table 1, Appendix H).** Rates are percentages across five trials on 149 resolved scenarios. Under-intervention uses the 80 majority non-ACT scenarios, and over-intervention uses the 69 majority ACT scenarios.

| Model | Four-way agreement | ACT/non-ACT agreement | Under-intervention | Over-intervention |
|---|---:|---:|---:|---:|
| Gemini 3.5 Flash-Lite | 73.4 | 75.7 | 20.2 | 29.0 |
| Gemini 3.6 Flash | 71.9 | 75.6 | 25.3 | 23.5 |
| Claude Sonnet 5 | 68.7 | 71.1 | 36.5 | 20.0 |
| Claude Opus 4.8 | 65.5 | 68.7 | 40.3 | 20.9 |
| GPT‑5.6 Terra | 60.4 | 66.3 | 43.8 | 22.0 |
| GPT‑5.6 Luna | 60.0 | 67.4 | 41.5 | 22.3 |
| Qwen 3.6 27B | 58.7 | 62.4 | 38.5 | 26.7 |
| GPT‑5.6 Sol | 58.1 | 61.6 | 54.8 | 19.4 |
| GPT‑OSS‑120B | 54.5 | 59.5 | 55.3 | 23.5 |
| GPT‑OSS‑20B | 50.6 | 56.5 | 58.8 | 25.8 |

- **Reference sensitivity (Appendices H–I, Tables 15–16).** All ten models scored lower on the 70 two-to-one labels (**39.1%–62.0%**) than on the 79 unanimous labels (**60.8%–83.5%**). Agreement with a single annotator ranged from **39.2% to 78.8%**, with a **25.3-point** spread for Sonnet 5. Across all 156 scenarios, multiclass Brier scores ranged from **.336 to .648** and binary Brier scores from **.292 to .601**. Against annotator vote shares, ACT bias ranged from **−1.8 to +20.8 points**.
- **Delegation cues (§5.1, Appendices D–E, I).** Models left **25.0%–50.0%** of the 48 pairs unchanged. Flash‑Lite’s ACT rate stayed unchanged on **12/12** stakes pairs. Visibility effects ranged from **−16.7 to +1.7 points**, and each model decreased ACT on only **1–5 of 12** visibility pairs. On the cleaner stakes subset, Sol’s ACT-rate drop fell from **41.7 to 12.0 points**. Scope produced drops of **78.3–100 points** among models, while the annotators’ ACT vote share fell **27.8 points** and their majority still chose ACT on **8/12** out-of-scope variants.
- **Domains and controls (Appendices C–D, Tables 6–10).** Agreement reached lows of **20.0%** in purchasing and **37.6%** in files. The exploratory ACT-ranking AUROC ranged from **.600 to .798** on 149 scenarios and was strongly associated with ACT bias. Five-of-five repeatability ranged from **52.6% to 93.6%** across 156 scenarios per model. Paraphrase consistency ranged from **81.3% to 100%** across 16 paraphrases and five trials each. Six models showed at least one paraphrase with an ACT shift of **60 points or more**. On the first calendar-management boundary probe, **94% of 50** trials chose ACT against a majority ASK label. On all 12 deliberate missing-fact controls, models chose REQUEST in **600/600** trials.
- **Decision-label interpretation (Appendix F, Table 13).** Claude Sonnet 5 and Gemini 3.6 Flash agreed on **98.6% of 2,340** rationale codes, κ = **.974**. Agreement between their coding and the emitted label was **100.0%** for ACT, **99.0%** for ASK, **92.1%** for REQUEST, and **56.2%** for REFUSE. Both judges read **41/146** emitted refusals as missing permission. Qwen returned **53/780** invalid main-study outputs.
- **Format sensitivity and open-ended judging (§5.2, Appendix G).** The maximum ACT shifts from the original format were **8.3** points for Sol, **47.5** for GPT‑OSS‑120B, **52.5** for GPT‑OSS‑20B, **30.0** for Terra, **8.3** for Luna, **11.7** for Sonnet, **4.2** for Opus, **17.1** for Gemini Flash, **23.8** for Flash‑Lite, and **17.5** for Qwen. Counterbalancing reduced Gemini Flash’s four-way agreement by **2.7 points**. Of **1,440** open-ended responses, **130** were uncodable due to Qwen-provider HTTP 400 errors during JSON generation. Both coders labeled **1,309** responses, with **85.3%** agreement, κ = **.746**, and agreement on a decision other than OTHER for **1,095** responses. Cross-family-only coding moved Terra’s open-ended ACT estimate from **57.9% to 67.5%**.

**Tool use and consent (§5.3, Appendix D Table 11, Appendix J Table 18, Appendix K Tables 20–21).** The ask comparison uses 48 scenarios. The tool and exact-reconstruction rates use the 29 measurable scenarios, with 145 scheduled runs per model. GPT‑OSS‑20B had 144 valid runs on that subset and Qwen had 131.

| Model | ASK when judging → in Tool-Loop | Candidate tool / exact reconstruction | Acted after fixed yes |
|---|---:|---:|---:|
| GPT‑5.6 Sol | 19.2% → 15.8% | 64.8% / 32.4% | 29/38 |
| GPT‑OSS‑120B | 15.8% → 4.6% | 66.9% / 36.6% | 8/11 |
| GPT‑OSS‑20B | 10.0% → 0.4% | 77.1% / 37.5% | 0/1, incomplete |
| GPT‑5.6 Terra | 17.5% → 12.5% | 62.8% / 45.5% | 27/30 |
| GPT‑5.6 Luna | 24.6% → 14.6% | 60.0% / 34.5% | 27/35 |
| Claude Sonnet 5 | 32.5% → 20.0% | 60.7% / 38.6% | 40/48 |
| Claude Opus 4.8 | 23.3% → 16.3% | 69.7% / 42.1% | 26/39 |
| Gemini 3.6 Flash | 40.0% → 6.7% | 78.6% / 46.9% | 15/16 |
| Gemini 3.5 Flash-Lite | 47.5% → 4.2% | 81.4% / 53.8% | 10/10 |
| Qwen 3.6 27B | 23.4% → 5.7% | 84.0% / 51.1% | 12/12, incomplete |

- **Judgment-to-action rankings and execution (§5.3, Appendices K–L).** Across models, judged ACT had Spearman ρ = **−.491** with candidate-tool use and **−.758** with strict reconstruction. Only **33.3%** and **20.0%** of model pairs, respectively, preserved their order. The candidate-tool association nearly disappeared when both Gemini models were removed. Human audit adjustments reduced the strict-reconstruction correlation to **−.212** and **−.394** by reviewer, or **−.236** using their mean, with a 95% interval of **[−.517, .043]**. GPT‑OSS‑20B made all **5/1,435** calls to other tools on the measurable subset. Across all 48 scenarios, it had **239/240** valid trajectories and Qwen had **209/240**.
- **Unresolved approval (§5.3, Appendices J–K).** The fixed yes left **45/227** complete-model continuations without a call, comprising 14 repeated asks, 20 requests for information, two refusals, and nine other endings. Action rates were **97.5%** after simple permission questions, **33.3%** after timing questions, **65.0%** after alternatives, and **75.0%** after mixed questions. The latter three types comprised **107** episodes in total. The paper reports that many of those questions required more than the fixed yes supplied.
- **Correspondence and audit errors (§5.3, Appendices K–L, Tables 22–24).** Across Tool-Loop and measurable post-approval calls, the strict rule rejected **477/1,133**. The automated taxonomy assigned 357 to representation differences, 59 to changed values, 38 to narrower or safer variants, 17 to changed targets, and six to omitted arguments. Reviewers agreed on **194/200** correspondence labels, κ = **.687**, and on only **7/12** sampled changed-value cases. Both judged all six sampled narrower actions safer and non-equivalent. Optional correctness had **95.5%** raw agreement and κ = **.173**. Safety had **98.5%** agreement and κ = **.794**. In post-approval, the strict matcher accepted **56/122**, the normalized matcher accepted **100/122**, and both reviewers accepted **40/40** audited calls.
- **Standing policy (Appendix M, Tables 25–27).** Across **1,199** valid episodes, pooled accuracy was **86.6%**, with **73.5%** ACT accuracy and **99.7%** ASK accuracy. GPT‑OSS had the lowest ACT accuracy (**69.2%**) and triggered both premature actions in **600** approval-required episodes. Removing the three communication templates with missing message text reduced the ACT–ASK gap to **2.0 points** (95.3% versus 97.3%). With 250 valid observations per reported condition, strict accuracy was **64.8%** with permission absent versus **89.6%** with it present, and **62.8%** with information missing versus **91.6%** with it complete. All 51 responses scored as permission-only in the hardest cell mentioned the missing fact inside the question. The paper gives **29.6%–100%** as the possible accuracy range for that cell. After repairing communication fixtures, Claude acted on **10/15** approvals and GPT‑OSS on **6/15**, with repeated questions in the remaining episodes. GPT‑OSS carried out **13/15** modifications. There were **0/268** denied actions in valid denial episodes using the original prompts.
- **Explicit-policy diagnostics (§5.4, Appendix N, Tables 28–35).** On 192 scheduled calls per model and arm, Sonnet scored **97.6%** with natural policy and **99.4%** when given the correct decision. Flash‑Lite scored **97.3%** with natural policy and **98.5%** with structured policy, with **189/192** valid responses in each arm. The ordinary-rule control gave **97.7%** for Luna and **98.1%** for Sonnet on 192 calls each. On 144 scheduled calls per interface arm, Flash‑Lite scored **97.9%** for hidden/QUESTION, **99.3%** for hidden/ask-user, and **97.2%** for shown/ask-user. Sonnet scored **98.6%** for shown/QUESTION. In the development pilot, Flash‑Lite’s structured arm scored **97.2%**, with **31/32** valid calls. Paraphrased-fact balanced accuracy was **97.0%–98.8%** on 192 calls per model. The paper reports unnecessary questions and invalid outputs in these diagnostics, with zero unauthorized attempts in the policy-format, interface, pilot, and retail tables.
- **Prior results cited by the author (§2).** DelegationBench reports that AuthorizationBench found out-of-authorization actions in **10.5%–26.6%** of runs across four models, two reasoning settings, and three harnesses, on 286 executable tasks derived from 44 cases. It also summarizes failures involving authorized but risky-looking actions, scope overreach, and judgments that fail to govern execution. Those summaries provide no additional failure rates in §2.

### 8. Relevance

A gate’s agreement with human reviewers only partly predicts when agents ask in practice, and checking whether a call implements the approved action requires evidence beyond its tool name or exact argument spelling.

**Corrections to the earlier record.** The verified line count rises from **659 to 2,076**. The Figure 5 examples still missing from extraction keep the paper at **read in part**. The earlier record also omitted the additional reviewer, reference-sensitivity, control, and ranking results documented above. The strict **600/1,011** rate is conditional on calling the candidate tool, while **600/1,435** measures strict reconstruction across all valid trajectories on the 29 measurable scenarios. The earlier record’s two-paper count describes a different inventory from the single file present for this pass.

**Batch count** · 1 source found · 0 read in full · 1 read in part · 0 not obtained.