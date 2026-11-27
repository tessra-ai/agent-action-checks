# Phase 0 research map, batch B4: what the makers of decision models have published

Scope: primary pages from five makers. These are TypeSafe AI (Jev), Jared Palmer (Kev), OpenAI (Decisions API), Microsoft (Microsoft-Decision-1) and Google (Gemini Decision 1). They cover how the models work, how they are trained and evaluated, where they fail, and their use for checking or gating agent actions. I read only `post.md` and `prior_work.md` in the stage folder, plus web sources. Downloads are in `/home/user/agent-action-checks/experiments/2026-11-27-idea-loop/papers/side_a/<one folder per source>/`. One note on method: every quote below was checked by script against the downloaded text, ignoring differences in whitespace. The one exception is the Google benchmark table, which I transcribed from the image.

## Table of sources

| ID | Title | Group | Read status |
|---|---|---|---|
| A1 | Introducing System One Models & Jev (blog) | TypeSafe AI (Jev) | read in full (text and FAQ answers; charts and videos not viewed) |
| A2 | AI primer (docs: RLCD) | TypeSafe AI | read in full |
| A3 | Model jaggedness (docs: failure modes) | TypeSafe AI | read in full |
| A4 | Models + Model changelog (docs) | TypeSafe AI | read in full |
| A5 | Confidence; Routing by confidence; Routing by probability (docs) | TypeSafe AI | read in full (interactive widgets not run) |
| A6 | Tool-call safety gate (cookbook) | TypeSafe AI | read in full |
| A7 | Verifying LLM answers against their source (cookbook) | TypeSafe AI | read in part |
| A8 | SDE cascade (cookbook) | TypeSafe AI | read in part |
| A9 | Don't Call It a Decision Model (blog) | TypeSafe AI | read in full (figures not viewed) |
| A10 | Jev: For the builders AND dreamers (Jev 1.14 release blog) | TypeSafe AI | read in full (eval chart not viewed) |
| A11 | Lies, Damned Lies, and Benchmarks (blog) | TypeSafe AI | read in full |
| A12 | typesafe.ai home page | TypeSafe AI | read in part |
| A13 | WorkflowEvals README + evals.typesafe.ai pages | TypeSafe AI | read in part |
| B1 | Kev README (GitHub) | Kev (Jared Palmer) | read in full |
| B2 | Kev-4B model card | Kev | read in full |
| B3 | Kev-27B model card | Kev | read in part |
| B4 | Kev 1.0 release notes | Kev | read in full |
| B5 | Kev PLAN.md / research archive | Kev | not obtained |
| C1 | Build more responsive apps with the Decisions API (blog) | OpenAI | read in full (live demo not run) |
| C2 | Decisions developer guide | OpenAI | read in part |
| C3 | API reference: Create a decision | OpenAI | read in part |
| D1 | Introducing Microsoft-Decision-1 in Microsoft Foundry (blog) | Microsoft | read in full (video not viewed) |
| D2 | Microsoft-Decision-1 Foundry catalog model card | Microsoft | read in full (text embedded in the page; one sentence cut off in the source) |
| D3 | Command Line blog on Microsoft-Decision-1 | Microsoft | not obtained |
| E1 | Gemini Decisions API: Fast, calibrated multimodal decisions (blog) | Google | read in full (including the benchmark table image) |
| E2 | Decisions API guide (AI Studio docs) | Google | read in part |
| E3 | Gemini Decision 1 model page (docs) | Google | read in full |

---

## Group A: TypeSafe AI (maker of Jev)

### A1. Introducing System One Models & Jev
1. https://typesafe.ai/blog/introducing-system-one-models-and-jev. Diogo Almeida (founder, TypeSafe). 15 Sep 2026. Group A.
2. **Read in full.** I read the text and the FAQ answers, which I pulled from the page data because they are collapsed on the page. I did not view the charts or videos.
3. This is the launch post for Jev, the "first System One Model". It describes "a new model architecture, parallel sampler ... and training method we call Reinforcement Learning for Calibrated Decisions (RLCD)". It reports "workflow evals" in which every model runs the same coded workflow. Each model is scored against the average of GPT-6 Astra and Fable 5.1, used as reference probabilities.
4. Data: four internal workflows, written by TypeSafe's "model capabilities team". The reference answers come from GPT-6 Astra and Fable 5.1. There is a side-by-side demo against GPT-5.6 Terra. No case counts are given in the text.
5. Numbers: price $0.042/MTok input, output free; latency 70–500 ms; "193.6x faster, 444.6x cheaper" (from the workflow evals; TypeSafe expects these "are on the higher end of real world gains"). On type errors: "Our number is not empirical. Schema matching is guaranteed". No accuracy or calibration figures appear in the text.
6. Open, in their words:
   - "We want to hear which decisions you need to automate, where Jev works, and where it falls short." (What's next)
   - FAQ: "We deliberately chose not to publish performance against public benchmarks."
   - On training data: "We make all the data ourselves." The training method is not disclosed ("we'd have to hire you").
7. Frontier models failing: "Even if prompted for a confidence estimate, models tend to be overconfident and inconsistent." (comparison table, no number). LLMs given the policy as a prompt "tend to do significantly worse than using the workflow itself" (Workflow evals, no number in the text).
8. Bearing: this is the vendor's own account of RLCD. It names RLCD only by its aim, with no objective, data or calibration numbers. The vendor's evals score against a frontier-model consensus, the same kind of reference the post uses for its labels.

### A2. AI primer (RLCD)
1. https://docs.typesafe.ai/introduction/machine-learning-primer.md. TypeSafe AI (docs). Undated. Group A.
2. **Read in full.**
3. Explains why TypeSafe trains with RLCD rather than RLHF or RLVR. It defines the "output contract": no text, only decisions and probabilities, and "Higher probability should correspond to a greater chance that the answer is correct."
4. Data: none.
5. Numbers: none. It gives only the textbook meaning of calibration (0.2 → about 20%, and so on).
6. Open: nothing is stated as open. It cautions: "These rates describe groups of predictions, not a guarantee about any single answer."
7. Frontier models failing: none quantified. It argues RLHF "can also reward sycophancy and confident-sounding hallucinations."
8. Bearing: this is the most explicit primary description of how Jev is trained ("RLCD ... trains Jev to return decisions and calibrated probabilities instead of generated text"). It gives no objective, data or measured calibration.

### A3. Model jaggedness (documented limitations)
1. https://docs.typesafe.ai/model-jaggedness.md. TypeSafe AI (docs). Undated; covers Jev 1.13/1.14. Group A.
2. **Read in full.**
3. Lists nine known failure modes, each with a workaround: literal reading; maths and counting; date and time comparison; indirection; large state full of irrelevant detail; adversarial content; contradictory instructions and criteria; choice option order (it "leans toward the option that comes first"); generation.
4. Data: none.
5. Numbers: none.
6. Open, in their words:
   - "Jev isn't perfect. Here are some jagged edges we are aware of. Many of these will be fixed in later versions." (header)
   - On adversarial content: "We expect to improve on this in the future."
7. Frontier models failing: none. The page is about Jev's own failures. These include "Accuracy falls as the state grows with content unrelated to the decision" and "Jev answers the question you wrote, not the one you meant."
8. Bearing: these are the vendor's documented limits that matter for the post's packets. The packets are long (95th percentile 8,996 tokens) and full of records, which brings in irrelevant state, dates and amounts, and literal reading.

### A4. Models and Model changelog
1. https://docs.typesafe.ai/models.md and https://docs.typesafe.ai/changelog.md. TypeSafe AI. Jev 1.14 is dated 14 Oct 2026. Group A.
2. **Read in full** (both pages).
3. Specifications for Jev 1.14 and 1.13, aliases, long context, and how customers customise Jev.
4. Data: none.
5. Numbers:
   - Context is 64k tokens per request and 32k per question by default; an opt-in header raises both to 262k.
   - Price is $0.042/MTok.
   - Jev 1.14 adds better multilingual support, the Box question type, and images.
   - "Jev is not fine-tuned or LoRA-adapted with customer data"; "the same weights serve every account."
6. Open, in their words: long context "is slower and less accurate than staying within the default limits". Also: "An alias moves when a new release ships, so its answers can change without any change to your code."
7. Frontier models failing: none.
8. Bearing:
   - The post's packets fit Jev's default 32k-per-question limit.
   - Jev cannot be fine-tuned, so domain fitting happens only through the wording of each question.
   - Results depend on the pinned version; `jev-latest` moved to 1.14 in October 2026.

### A5. Confidence; Routing by confidence; Routing by probability
1. https://docs.typesafe.ai/confidence.md, https://docs.typesafe.ai/patterns/confidence-routing.md and https://docs.typesafe.ai/patterns/probability-routing.md. TypeSafe AI. Undated. Group A.
2. **Read in full** (interactive widgets not run).
3. Defines `confidence` as a statistic computed from the probabilities.
   - For a Choice question it is (p_max − 1/n)/(1 − 1/n).
   - For a Score question it is based on the average distance between levels.
   - A Noul (yes/no) answer has no confidence field; |2p−1| is suggested instead.
   - It recommends risk-scaled thresholds and a three-way act / review / don't-act split.
4. Data: worked examples only, such as four bug reports answered by `jev-1.14.0`.
5. Numbers: suggested starting thresholds for a Noul are 0.7 and 0.3. Example thresholds include p < 0.67 → route to a human.
6. Open, in their words:
   - "The correct threshold values depend on your domain and the performance of the model for your use case."
   - "Give the band between 0.3 and 0.7 its own outcome in code rather than rounding it to one side."
7. Frontier models failing: none.
8. Bearing: the vendor recommends an uncertainty band with its own outcome, which is structurally the post's cascade band. It also warns that confidence "is different from the probability that the selected answer is correct."

### A6. Tool-call safety gate (LangChain cookbook)
1. https://docs.typesafe.ai/cookbooks/langchain_safety_gate.md. TypeSafe AI. Numbers from `jev-1.14.0` with a `gpt-5.5` agent, run 2026-11-24. Group A.
2. **Read in full.**
3. Before a customer-support agent runs a tool, Jev decides run, review or refuse. There are two builds:
   - LangChain middleware: one Noul asking whether the customer asked for this action, plus one Noul asking whether approval is needed.
   - A custom middleware: one three-way Choice, with a confidence threshold of 0.4 that sends low-confidence calls to a person.
   Both are scored on recorded tool calls against labels the authors wrote.
4. Data: a mock ceramics shop with six tools. There are 24 hand-labelled proposed tool calls, 8 each of run, review and refuse. They include a refund larger than asked, another customer's order, a third party asking, a prompt injection, and a wrong customer id.
5. Numbers:

   | Gate | Agrees with label | Runs unattended | Median time |
   |---|---|---|---|
   | Jev, LangChain middleware | 24/24 | 8/24 | 0.12 s |
   | Jev, custom middleware | 24/24 | 8/24 | 0.06 s |
   | Name + amount rule | 16/24 | 11/24, of which 3 should have been refused | – |
   | Name-based rule | 14/24 | 6/24 | – |

   - Jev's lowest confidence was 0.66 (call 19, a third party asking).
   - With the customer's account left out of the state, call 24 flips from refuse (0.87) to review (1.00).
6. Open, in their words:
   - "Keep the threshold anyway, because your agent will see tool calls that are not in this set" (grading section).
   - "In a live test run, the LLM might never propose an action that the customer did not ask for."
7. Frontier models failing: none. The baselines are rules, not LLM judges.
8. Bearing: this is the closest vendor material to the post's agreement question ("Is the action ... one that the authenticated customer did not ask for?"), gating before execution. The test set is tiny, hand-made and labelled by the vendor. It also shows how much the state's contents matter: "So put every fact the decision depends on into the state."

### A7. Verifying LLM answers against their source
1. https://docs.typesafe.ai/cookbooks/verify_llm_outputs.md. TypeSafe AI. `jev-1.14.0`, run 2026-11-07. Group A.
2. **Read in part.** I read all the prose and printed outputs. Code cells were only partly read.
3. Three Noul questions per answer (answerable, declines, supported) are combined into one risk score. Answers with risk ≥ 0.2 go to review.
4. Data: 1,000 MuSiQue dev questions (473 answerable), each with 20 paragraphs, answered by `gpt-6-luna`.
   - The right/wrong labels come from a Jev reference match (739 answers matched).
   - The remaining 261 were re-checked by `gpt-6.1-sol`: 146 right, 115 wrong.
5. Numbers:
   - 88.5% of all answers were right.
   - At risk < 0.2 the check passes 727 (73%), of which 95.7% are right; it holds back 84 of the 115 wrong answers.
   - At < 0.3: 825 pass (94.2% right), 67 of 115 held back. At < 0.5: 917 pass, 41 held back. At < 0.7: 965 pass, 21 held back.
   - 31 wrong answers passed. 18 answer a related question; 13 are refusals where Jev's `answerable` was also low (0.10–0.19).
6. Open, in their words:
   - "Those 100 helped make the choice, so the results on them are not a fair test."
   - "Jev missed the same connection between paragraphs that the LLM missed."
7. Frontier models failing: `gpt-6-luna` was wrong on 115 of 1,000 answers. This is an answering model, not a judge.
8. Bearing: this is the vendor's nearest analogue to the statement question (is a claim supported by the given evidence?). It uses model-made labels and has the same blind spot where the checker shares the generator's misses.

### A8. SDE cascade
1. https://docs.typesafe.ai/cookbooks/sde_cascade.md. TypeSafe AI. `jev-1.14.0`, run 2026-11-05. Group A.
2. **Read in part.** Some wrapped bullet lines were dropped in my text extraction; the result tables and main bullets were read.
3. A cheap model answers first. Jev checks each rule with one Noul per rule, and escalates to a reasoning model if any rule's probability is above a threshold (0.7 in the example). The decision rule is a max, not a mean.
4. Data: 1,000 NATURAL PLAN calendar tasks. The cheap model is `gpt-6-luna`; the strong one is `gpt-6.1-sol` at high reasoning.
5. Numbers:
   - Luna alone: 92.6% right at $0.16 per 1,000 tasks. Sol-high alone: 98.1% at $1.89.
   - 72 of Luna's 74 wrong answers pass the schema check.
   - Escalating 3% → 94.9% for $0.26; 13% → 96.5% for $0.49; 54% → 98.1% for $1.31.
   - Jev's checks cost $0.04 per 1,000 tasks.
6. Open: nothing stated as open. Design caution: "the verifier has to cost far less than the reasoning rung, or the cascade saves nothing". A single "is this answer right?" question "returns one score that cannot say what went wrong".
7. Frontier models failing: Luna wrong on 74 of 1,000 (a generator, not a judge).
8. Bearing: this is a vendor-published cascade with Jev as the checker. Unlike the post's cascade, Jev decides whether to escalate rather than acting on its own answer when confident. It argues for narrow per-rule questions over one broad question.

### A9. Don't Call It a Decision Model
1. https://typesafe.ai/blog/dont-call-it-a-decision-model. Allie Laabs (DevRel, TypeSafe). 3 Nov 2026. Group A.
2. **Read in full** (figures not viewed).
3. Argues against one large Choice question holding all the business logic ("prompt gymnastics"). Instead, code should compute facts and Jev should answer only atomic judgments, giving an inspectable trace. The worked example is a customer-service workflow covering fraud, handoff, refund and retention.
4. Data: one illustrative case.
5. Numbers: illustrative probabilities only, for example reports_unauthorized 0.94.
6. Open: nothing stated as open.
7. Frontier models failing: none.
8. Bearing: this is the vendor's own case for narrow questions over one broad judge. "Jev makes judgments, code makes decisions."

### A10. Jev 1.14 release ("Jev: For the builders AND dreamers")
1. https://typesafe.ai/blog/jev-1-14. TypeSafe AI (no author named). 14 Oct 2026. Group A.
2. **Read in full** (text). The internal-eval chart was not viewed, and its numbers are not in the text.
3. Releases Jev 1.14 with images, Box and long context behind "danger zone" headers. It shares an internal intelligence measure against open-weight models only.
4. Data: an internal validation set, not described.
5. Numbers: none in the text. jev-1.13.0 deprecation notice: 60 days.
6. Open, in their words: "we think there is still way too much jaggedness for us to vouch for these for production use cases" (about the danger-zone features). Also: "Jev, like all models, is less reliable on longer contexts".
7. Frontier models failing: none.
8. Bearing: TypeSafe itself warns about reliability on long contexts and about version drift.

### A11. Lies, Damned Lies, and Benchmarks
1. https://typesafe.ai/blog/antibenchmaxxing. TypeSafe AI (author not shown in the text). 11 Sep 2026. Group A.
2. **Read in full.**
3. States TypeSafe's evaluation policy: no public benchmark tables, and dated internal snapshots that are retired after posting.
4. Data: none.
5. Numbers: none on Jev.
6. Open, in their words: TypeSafe commits to "no standard benchmark table in our model releases". Also: "New evals will be dated snapshots and immediately retired once posted rather than hill-climbed."
7. Frontier models failing: anecdotes about benchmark gaming only.
8. Bearing: this explains why there is no vendor-published accuracy or calibration evidence for Jev.

### A12. typesafe.ai home page
1. https://typesafe.ai/. TypeSafe AI. Page undated (it showed a clock of 16 Nov 2026). Group A.
2. **Read in part.** The FAQ answers ("What is Jev good at? Where does it struggle?", "Can Jev still get things wrong?", "Is Jev deterministic?") load with JavaScript and were not in the fetched page.
3. Marketing page.
4. Data: none.
5. Numbers: "193.6x Faster, 444.6x Cheaper" (workflow evals); "Zero Hallucinations"; $42 per billion input tokens; "238x lower input price than Claude Fable 5.1".
6. Open: not obtained (FAQ answers missing).
7. Frontier models failing: none quantified.
8. Bearing: the marketing claims ("zero hallucinations") are not evidence. TypeSafe's own limitations are in A3.

### A13. WorkflowEvals README and evals.typesafe.ai
1. https://github.com/typesafe-ai/WorkflowEvals (README) and https://evals.typesafe.ai (overview and Agent Trace Observability pages). TypeSafe AI. Undated; default model jev-1.13.0. Group A.
2. **Read in part.** The README and the overview and agent-trace page text were read. The per-model results appear only in plots, which I did not obtain.
3. Four coded workflows with case counts: invoice processing 150, customer service 204, agent trace observability 111, security incidents 240. Models are scored by agreement with reference labels made from GPT-6 Astra and Claude Fable 5.1 at high thinking.
   - The agent-trace workflow's first step is that every irreversible action "is measured against what it was permitted to do at that point in the run."
4. Data as above. Metrics are `exact_actions` and `primary_action`.
5. Numbers: per-model results not obtained. The overview says that, averaged across the four tasks, "every model is more accurate, cheaper and faster in the workflow" than with the policy as a prompt (no numbers in the text).
6. Open, in their words: "we assume that the code is correct, and measure against the current smartest large models."
7. Frontier models failing: the prompt-only versus workflow gap is asserted for all models; no numbers in the text.
8. Bearing: TypeSafe's main public eval uses frontier-model consensus as the reference, like the post's labels. Kev's maker later retired TypeSafe's public evals for that reason (B4).

---

## Group B: Kev (Jared Palmer), the open Jev-like family

### B1. Kev README
1. https://github.com/jaredpalmer/kev (README.md on main). Jared Palmer. Kev 1.0, released about 1 Oct 2026. Group B.
2. **Read in full.**
3. Kev is a family of small decision models at 0.8B, 4B, 9B and 27B, built on Qwen3.5 and Qwen3.8. Each is a LoRA adapter plus a "pointer head" scoring each option against a `<decide>` token. It serves TypeSafe's System One API, so the TypeSafe SDK works unchanged.
   - Training uses cross-entropy, and each checkpoint has one fitted temperature.
   - "No Jev outputs were used for training."
4. Data: the base training set `decision-v7` (10,000 records from ten public datasets, 896 generated policy examples, and 1,680 records from generated rule structures) plus follow-up stages. Evaluation suites are frozen. Jev was compared through the Vercel AI Gateway on the development splits only.
5. Numbers:
   - New-source accuracy (development/test): Kev-4B 0.817/0.838; Kev-27B 0.851/0.889; Jev 0.857 (development).
   - breadth-v1 index: Kev-4B 38.0; Kev-27B 52.3; Jev 54.0.
   - Share of new-source decisions automatable at a 5% error budget: Kev 4B–27B 0.52–0.69; Kev-0.8B 0.14; Jev 0.70.
   - Wrong answers given probability ≥ 0.9: Kev-9B 2.4%, Jev 3.7%.
   - "Unknowable" records still answered with confidence ≥ 0.9: Kev-9B 0%, Jev 9%.
   - Validated context is 8,192 tokens for 0.8B, 4B and 9B, and 65,536 for 27B.
   - Fine-tuning on an example support workload: Kev-4B 67.7% → 73.6%, and automation at 5% error 34% → 48% (1,050 generated records).
   - Fine-tuning from the base on 836 support-tool decisions dropped Kev's own eval score to 0.33; starting from the released checkpoint (`--init_from`) kept 0.83 and reached 0.88 on the new domain.
6. Open, in their words:
   - "With 400 records, the gain on the example workload was inside the noise." (Fine-Tune section)
   - "Calibration is a single temperature. It can't reorder confidences" (Limitations)
   - "Changing option order can change an answer." (Limitations)
7. Frontier models failing: none. Jev's failure rates are listed above.
8. Bearing: the maker's own guide to fine-tuning Kev puts the post's 435–488 records per fold near its "inside the noise" regime. Kev-4B's validated context (8,192) is below the post's 14 longest packets.

### B2. Kev-4B model card
1. https://huggingface.co/jaredpalmer/kev-4b (README, revision `139fdd94`). Jared Palmer. Published 2026-09-24; part of Kev 1.0. Group B.
2. **Read in full.**
3. A LoRA adapter (rank 16) and pointer head on a frozen Qwen3.5-4B-Base, trained in four stages: base recipe, dates and missing evidence, CFPB documents, then skills plus developer tooling. The temperature is T = 2.41, fitted on in-distribution development rows.
4. Data: the training stages listed above (12,576 + 1,425 + 5,219 + 6,000 + 5,320 records). Evaluation on breadth-v1 (14 held-out datasets), transfer-v4, hard-v1, devtools-v1, documents-v1 and longdoc-v1 (CUAD).
5. Numbers:
   - breadth-v1 test: 0.690 versus Jev 0.757; index 38.0 [35.5, 41.3] versus 54.0.
   - transfer-v4 locked test (656 questions): 0.838, Brier 0.224, ECE 0.017.
   - Development coverage at ≤ 5% error: 0.620 versus Jev 0.70.
   - MMLU-Pro: 0.565 versus 0.840.
   - Date-arithmetic `deadline` policy: 0.65 versus 0.95.
   - Prompt injection (development): 0.753 versus Jev 0.893. When2Call: 0.660.
   - Unanswerable items answered with p ≥ 0.9: Kev 0.00, Jev 0.09.
   - Accuracy change against the 8k reference on CUAD: 16k −1.1 pp [−3.4, +1.2]; 32k −5.8 [−9.0, −2.8].
6. Open, in their words: "Its largest gains are in distribution." and "Calibration is one in-distribution temperature." (Limitations). Also "Calibrated probabilities can create unwarranted trust." (Risks)
7. Frontier models failing: none. Jev is the comparison.
8. Bearing: this is the stock model the post fine-tuned. The maker documents a 16-point index gap to Jev out of domain, a validated context of 8,192 tokens (training states were at most 7,552), and gains concentrated in distribution.

### B3. Kev-27B model card
1. https://huggingface.co/jaredpalmer/kev-27b (README). Jared Palmer. v2 released 2026-09-30. Group B.
2. **Read in part.** The whole card body was read; the YAML metadata header was not.
3. v2 fine-tunes every weight of Qwen3.8-27B for one epoch on 145,840 records, then averages it 0.85/0.15 with v1 (the LoRA version). Temperature T = 1.32, fitted on held-out datasets.
   - The training data includes agent-session questions (4,875), prompt injection (2,699) and grounding, i.e. whether a claim is supported by a document (5,655).
4. Data: as above. Labels come from code or open-weight models; "No output of Jev ... was used." Contamination screening removed 6,388 records.
5. Numbers:
   - breadth-v1 index: 52.3 versus Jev 54.0 and AutoJev-27B 50.0.
   - transfer-v4 locked test: 0.8887 versus v1 0.8963.
   - CUAD long-contract ECE: 0.053 versus v1 0.007.
   - agents-ood-v1: 0.988 / ECE 0.032. guardrails-ood-v1: 0.984.
   - MMLU-Pro: 0.675 versus Jev 0.840.
6. Open, in their words: "Treat the test margins as optimistic." (Selection). Also "Gains there measure held-out items of trained families, not transfer to new tasks."
7. Frontier models failing: none.
8. Bearing: JevAct's judge is "Kev-27B, a fine-tune of Qwen3.8-27B" (prior_work §1). This card shows two versions with different calibration on long inputs, and JevAct does not say which version it used.

### B4. Kev 1.0 release notes
1. https://github.com/jaredpalmer/kev/blob/main/docs/releases/kev-1.0.md. Jared Palmer. About 1 Oct 2026. Group B.
2. **Read in full** (including the maintainer's release-plan appendix).
3. Fixes the checkpoints of all four sizes, reports headline numbers, and documents an evaluation audit and known limitations.
4. Data: as in B1–B3.
5. Numbers:
   - breadth-v1 index: 23.3 / 38.0 / 41.0 / 52.3 for the four sizes, versus Jev 54.0.
   - Kev-0.8B When2Call test: 0.133, below chance.
   - `deadline` date arithmetic: 0.35 / 0.65 / 0.725 for the three smaller sizes, versus Jev 0.95.
   - A kernel change moved Kev-27B v1's probabilities by 0.03–0.06.
6. Open, in their words: the smaller sizes trail Jev on breadth-v1 test, "the smaller sizes are 13–31 points below". On Kev-0.8B: "do not use it for tool-call routing".
7. Frontier models failing: none.
8. Bearing:
   - The audit retired "TypeSafe's public evals (gold from two closed models, too few questions)". The maker of Kev judged consensus labels from two closed frontier models unsound for choosing between models, which is the same kind of reference the post's labels use.
   - It also retired WANLI because of annotator disagreement in its gold labels.

### B5. Kev PLAN.md / research archive
1. https://github.com/jaredpalmer/kev/blob/main/PLAN.md and git tag `research-archive-2026-09-24`. Jared Palmer. Group B.
2. **Not obtained.** I did not fetch these in this pass because I ran out of time for the batch. They reportedly record "what was tried, what helped, and what didn't" (B1).
3–8. Not available. I found no Kev paper. The README names none, and the model cards cite only themselves.

---

## Group C: OpenAI (Decisions API)

### C1. Build more responsive apps with the Decisions API
1. https://openai.com/index/decisions-api/. OpenAI. 22 Oct 2026 (general availability). Group C.
2. **Read in full** (interactive voice demo not run).
3. Announces general availability of the Decisions API, built on GPT-6 Luna. It has three answer types (predicate, choice, score), takes up to 400 questions per request, accepts JSON and image inputs, and integrates with GPT-Live.
4. Data: customer quotes, not evaluations.
5. Numbers:
   - Speed: "up to 10x faster than GPT-6 Luna through the Responses API".
   - Price: $0.10/M input tokens; cached input $0.01/M; no output charge.
   - Box: about 5x faster on 30 certificate-of-insurance cases, "with the same accuracy".
   - Datadog scores the risk of agent-generated shell commands before executing them: "40x faster p95 with comparable accuracy" (no denominator).
   - Sierra chooses the next action in live customer conversations at under 280 ms p95, about 3x faster and 90% lower cost per call, "with no drop in customer outcomes" (no denominator).
6. Open: nothing stated as open.
7. Frontier models failing: none.
8. Bearing: there are vendor-reported uses before execution on agent actions (Datadog) and in customer-service agents (Sierra), but no published accuracy, calibration, model card or training description.

### C2. Decisions developer guide
1. https://developers.openai.com/api/docs/guides/decisions. OpenAI. Undated (after general availability). Group C.
2. **Read in part.** All prose sections were read; the code samples were skipped.
3. Request and response semantics. The input can be an ordered conversation including "function or custom tool calls and outputs" matched by `call_id`. The guide also covers thresholds and prompt caching.
4. Data: none.
5. Numbers: 1–400 questions per request; `gpt-6-luna` is the only model; $0.10/M input.
6. Open: nothing stated as open. Cautions:
   - "Use labeled examples from your application to set thresholds for routing, filtering, or review."
   - Option wording matters: "changing a `value` can change the result even when its description stays the same".
7. Frontier models failing: none.
8. Bearing: it accepts agent transcripts natively, tool calls included, and says plainly: "Decisions returns typed answers; your application runs any actions those answers select." No calibration evidence is given.

### C3. API reference: Create a decision
1. https://developers.openai.com/api/reference/resources/decisions/methods/create. OpenAI. Group C.
2. **Read in part** (the first part of the body-parameter schema).
3. Schema for `POST /decisions`: input text up to 10,485,760 characters, message arrays, images and JSON parts.
4–7. No data, numbers or open problems. No failures reported.
8. Bearing: confirms the input formats only.

---

## Group D: Microsoft (Microsoft-Decision-1)

### D1. Introducing Microsoft-Decision-1 in Microsoft Foundry
1. https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/introducing-microsoft-decision-1-in-microsoft-foundry-for-decision-and-classific/4562742. Saumil Shrivastava (Microsoft). 9 Oct 2026. Group D.
2. **Read in full** (video not viewed).
3. Public preview of a decision model "built on Qwen3.5-9B". Listed uses include "agent controls" and "AI judging". Future versions are to be rebased on OpenAI and MAI models.
4. Data: internal use cases. Xbox Research labelled more than 10,000 pieces of feedback. A sample evaluation script uses three examples.
5. Numbers: Xbox Research reports "quality competitive with GPT-5 while running 80–100 times faster". Price $0.042/M input tokens. The benchmark results are deferred to the Command Line blog (D3).
6. Open, in their words: "Where confidence estimates inform automation or review thresholds, validate their calibration on your own data."
7. Frontier models failing: none.
8. Bearing: Microsoft puts the model forward for "agent controls" and for checking responses against criteria, but no measurements appear in this post.

### D2. Microsoft-Decision-1 Foundry catalog model card
1. https://ai.azure.com/catalog/models/Microsoft-Decision-1. Microsoft. Release date 8 Oct 2026 per the card. Group D.
2. **Read in full.** I read the card text embedded in the page. One sentence is cut off in the source ("Counterfactual bias tests w"), and one sentence is garbled ("Applications ion,").
3. A "decision-scoring model" post-trained by Microsoft on Qwen3.5-9B. The card calls it "a dense, decoder-only Transformer"; the Kev-4B card (B2) describes Qwen3.5 as hybrid. Training data is public datasets plus synthetic data, including "agent transcripts". Text only, with a 32,768-token context.
4. Data: "between 1 billion and 1 trillion tokens"; trained September to October 2026. Benchmarks cover reasoning and rule application, classification, retrieval, tool-use decisions, and more.
5. Numbers: none given. It says it "performs on par with leading decision models".
6. Open, in their words: "Scores can shift with phrasing and option ordering; poorly framed questions still return scores." (Known limitations). Also: "Calibration is strongest on familiar task types". It may underperform on "Specialized domains" and "Ambiguous or overlapping answer options".
7. Frontier models failing: none.
8. Bearing: lists "Agent guardrails: Evaluate proposed agent actions or tool calls before an integrating application permits execution" as a key use, without numbers.

### D3. Command Line blog on Microsoft-Decision-1
1. https://commandline.microsoft.com/microsoft-decision-1-model-foundry/. Microsoft. Around 9 Oct 2026. Group D.
2. **Not obtained.** The direct download returned HTTP 403. Only a summary generated by the fetch tool was available, which does not count as read.
3–8. Not recorded as read. Unverified claims in that summary (do not cite): 36 benchmarks and about 150,000 questions; about 1.3% of decisions change across eight input perturbations; about 35x faster than GPT-6 Sol at P50.

---

## Group E: Google (Gemini Decision 1)

### E1. Gemini Decisions API: Fast, calibrated multimodal decisions
1. https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/. Min Choi (Product Manager) and Felix Yu (Principal Scientist), Google DeepMind. 11 Nov 2026. Group E.
2. **Read in full**, including the benchmark table image.
3. Launches `gemini-decision-1` for closed-set decisions over text, images, audio, video and PDF. It takes up to 1,000 questions per request, input up to 256K tokens, and scores options "in a single forward pass".
4. Data: nine benchmarks compared across four models: Gemini Decision 1, TypeSafe Jev 1.14, GPT-6 Luna (OpenAI Decisions API) and Gemini 3.5 Flash-Lite. Dataset sizes are not given.
5. Numbers (accuracy unless noted; columns are Gemini Decision 1 / Jev 1.14 / GPT-6 Luna / Flash-Lite):

   | Benchmark | Gemini D1 | Jev 1.14 | GPT-6 Luna | Flash-Lite |
   |---|---|---|---|---|
   | JevBench (public split) | 92.2 | 90.0 | 90.9 | 86.6 |
   | Mind2Web Multimodal | 86.2 | 86.8 | 81.8 | 78.0 |
   | When2Call | 79.9 | 82.0 | 70.4 | 60.9 |
   | Top-1 ECE (7 shared evals, lower is better) | 0.0250 | 0.0494 | 0.0721 | 0.2104 |
   | Total price (7 shared evals) | $0.88 | $0.68 | $0.93 | $4.14 |

   - Footnote: "Refusals, safety blocks, and requests a model could not accept are scored as incorrect; every score uses the full benchmark as the denominator."
   - Latency: 150–250 ms end-to-end.
   - Internal use includes a "Safety layer for MCP tools in Search".
6. Open: nothing stated as open.
7. Frontier models failing: on When2Call (deciding whether to call a tool), Gemini 3.5 Flash-Lite scores 60.9 and GPT-6 Luna through OpenAI's Decisions API 70.4, against Jev 1.14's 82.0. Flash-Lite's ECE is 0.2104. All of this is in the benchmark table.
8. Bearing: this is the only vendor table that compares the three closed decision models head to head on agent-action-like tasks. Jev leads on both action benchmarks (Mind2Web, When2Call); Gemini Decision 1 has the lowest ECE. These are vendor-reported figures.

### E2. Decisions API guide (Google AI Studio docs)
1. https://aistudio.google.com/docs/decisions-api.md (redirect target of ai.google.dev/gemini-api/docs/decisions-api). Google. Undated (November 2026). Group E.
2. **Read in part.** All prose and tables were read; the code samples were skipped.
3. Request semantics and best practices.
   - Confidence "Equals the top outcome's probability, or `max(noul, 1 - noul)`".
   - Yes/no probabilities are clamped to the range 0.01–0.99.
   - Choice options are sorted alphabetically before evaluation.
4. Data: none.
5. Numbers: limits only (1,000 questions; 262,144-token context; 2–255 options).
6. Open: nothing stated as open. Cautions:
   - "Treat input as untrusted. User-supplied text can argue for its own classification."
   - "keep a human or a second check on high-stakes actions such as payouts"
   - "Send only the fields the questions need. Unrelated content lowers accuracy."
7. Frontier models failing: none.
8. Bearing: unlike OpenAI's API, "Conversation history, thought, and tool-call blocks aren't supported as input blocks". Agent transcripts must be turned into text. Its definition of confidence also differs from TypeSafe's (A5).

### E3. Gemini Decision 1 model page
1. https://ai.google.dev/gemini-api/docs/models/gemini-decision-1. Google. Latest update November 2026. Group E.
2. **Read in full.**
3. Specifications: inputs are text, image, video, audio and PDF; 262,144 input tokens; 0 output tokens; recommended for "policy checks across many rules at once" and "tool selection".
4. Data: none.
5. Numbers: $0.10/M input; no Batch API.
6. Open: nothing stated as open.
7. Frontier models failing: none.
8. Bearing: specifications only. There is no training description or model card in the usual sense; I found no Google technical report.

---

## Cross-cutting notes (no ideas proposed)
- **How these models are trained:**
  - TypeSafe describes RLCD only by its aim (A1, A2); I found no objective, data or calibration metric from the vendor.
  - Kev documents its full recipe: cross-entropy over options with a pointer head, plus one temperature (B1–B3).
  - Microsoft states only the base model and the categories of training data (D2).
  - OpenAI and Google publish no training description (C1–C3, E1–E3).
- **Documented failure modes shared across vendors:** sensitivity to option order and wording (A3, B1, D2, C2, E2); accuracy loss from irrelevant or long state (A3, A10, E2, B2); date and number arithmetic (A3, B2, B4); adversarial or self-arguing input (A3, E2).
- **Consent-like gating evidence from a maker:** only A6, with 24 hand-labelled calls. The other evidence is customer anecdotes without denominators (C1) or listed use cases with no numbers (D1, D2).
- **I found no primary source with a technical paper** for Jev, Kev, OpenAI Decisions, Microsoft-Decision-1 or Gemini Decision 1.
- **Seen but outside this batch's list of makers:**
  - arXiv 2610.17205v2, "Releasing the Inner Jev" (Geuter, Cheng, Alvarez-Melis), an academic recipe for open decision models. I read only the first page, so it is not counted.
  - TypeSafe's "Guardrails for LLMs" cookbook. I read part of it and left it out as off-topic (content safety).

## Count
- Sources found: 27
- Read in full: 17 (A1, A2, A3, A4, A5, A6, A9, A10, A11, B1, B2, B4, C1, D1, D2, E1, E3)
- Read in part: 8 (A7, A8, A12, A13, B3, C2, C3, E2)
- Not obtained: 2 (B5 not fetched; D3 HTTP 403)