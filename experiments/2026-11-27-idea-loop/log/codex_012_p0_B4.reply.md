# Phase 0 research map — B4: Decision-model makers

The closest maker-published source is TypeSafe’s **Customer Service** workflow. It uses the conversation, account records, and a pending proposal to choose the assistant’s next actions. Its workflow includes a consent branch and compares earlier assistant claims about refunds and card freezes with the records. The published results I could verify do not isolate exact-call consent or whether correcting a false claim would change the customer’s agreement. [Customer Service](https://evals.typesafe.ai/customer_service)

This map uses `post.md` and `prior_work.md` as context. All sources counted below are maker publications. The existing notes’ JevAct and JEV-as-a-Judge papers are outside this batch’s maker scope. For partial reads, the source entry identifies the material reviewed. Interactive chart values that I could not recover are left unreported.

| ID | Title | Group | Read status |
|---|---|---|---|
| T1 | Introducing System One Models & Jev | TypeSafe AI | Read in part |
| T2 | AI primer | TypeSafe AI | Read in full |
| T3 | Model jaggedness | TypeSafe AI | Read in full |
| T4 | Workflow evals | TypeSafe AI | Read in part |
| T5 | Customer Service | TypeSafe AI | Read in part |
| T6 | Agent Trace Observability | TypeSafe AI | Read in part |
| T7 | WorkflowEvals README | TypeSafe AI | Read in full |
| T8 | Tool-call safety gate | TypeSafe AI | Not obtained |
| T9 | Verifying LLM answers against their source | TypeSafe AI | Read in part |
| T10 | SDE cascade | TypeSafe AI | Read in part |
| T11 | Jev: For the builders AND dreamers | TypeSafe AI | Read in part |
| T12 | Double-checking citations | TypeSafe AI | Read in part |
| K1 | Kev README | Kev | Read in part |
| K2 | Kev-4B | Kev | Read in part |
| K3 | Kev-0.8B | Kev | Read in part |
| K4 | Kev-9B | Kev | Read in part |
| K5 | Kev-27B | Kev | Read in part |
| O1 | Build more responsive apps with the Decisions API | OpenAI | Read in part |
| O2 | Decisions | OpenAI | Read in part |
| O3 | GPT-6 Luna | OpenAI | Read in part |
| M1 | Introducing Microsoft-Decision-1, our model for fast decision-making | Microsoft | Read in part |
| M2 | Introducing Microsoft-Decision-1 in Microsoft Foundry for decision and classification workloads | Microsoft | Read in part |
| M3 | Deploy and use Microsoft-Decision-1.1 in Microsoft Foundry | Microsoft | Read in part |
| G1 | Gemini Decisions API: Fast, calibrated multimodal decisions | Google DeepMind | Read in part |
| G2 | Decisions API | Google DeepMind | Read in part |

## T1 — Introducing System One Models & Jev

1. **Source.** Diogo Almeida, 15 September 2026, TypeSafe AI launch post. [Introducing System One Models & Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev)
2. **Read status.** Read in part. Read the launch, model comparison, technical results prose, demos, outlook, and visible FAQ text. Chart values and expandable FAQ answers were unavailable in the retrieved text.
3. **What they did.** TypeSafe introduced a model that scores predefined answers in parallel and returns typed probabilities. It attributes the design to a new architecture, parallel sampler, and Reinforcement Learning for Calibrated Decisions (RLCD).
4. **Data.** Four internally designed workflows. The reference averages GPT-6 Astra and Claude Fable 5.1. General-purpose comparators use TypeSafe’s structured-output adapter. The side-by-side demo uses GPT-5.6 Terra at default reasoning.
5. **Reported results.** “Workflow evals” gives headline gains of 193.6× in speed and 444.6× in cost and describes these as high-end gains. In “Hallucination and Type-safety,” Jev’s 0% is a schema-match guarantee. This figure measures output validity.
6. **Open or future work.** “We can’t prove it isn’t subsidized” (“Evidence / Technical Results,” on pricing). “where Jev works, and where it falls short” (“What’s next,” describing feedback sought).
7. **Frontier failures.** “Side-by-side demonstration” shows one disagreement with Terra, on churn likelihood, which TypeSafe calls ambiguous. “Workflow evals” reports worse results for standalone prompts than for structured workflows without giving the numerical gap in the prose. “Hallucination and Type-safety” references OpenRouter type-error results whose model-level values I could not verify.
8. **Relation.** Establishes Jev’s bounded interface and the maker’s decomposition approach. Its workflow comparison measures agreement with model-derived references.

## T2 — AI primer

1. **Source.** TypeSafe AI, undated official documentation. [AI primer](https://docs.typesafe.ai/introduction/machine-learning-primer)
2. **Read status.** Read in full.
3. **What they did.** The primer contrasts RLHF, reinforcement learning with verifiable rewards, and RLCD. It describes RLCD’s goal as training Jev to return decisions and probabilities that track observed frequencies. It gives the objective at a conceptual level, with no reward equation, optimization recipe, or training-set inventory.
4. **Data.** No disclosed training corpus or evaluation sample.
5. **Reported results.** The 0.2, 0.8, and 1.0 examples illustrate what calibration means. They are hypothetical frequencies.
6. **Open or future work.** No explicit open problem or future experiment.
7. **Frontier failures.** “The problems with RLHF” raises qualitative concerns about incentives and uncertainty. It gives no scored judge failure.
8. **Relation.** This is TypeSafe’s public explanation of what RLCD aims to learn. It supplies no measured calibration guarantee for a particular gate.

## T3 — Model jaggedness

1. **Source.** TypeSafe AI, undated official documentation. The former Jev 1.13 URL redirects to this general page. [Model jaggedness](https://docs.typesafe.ai/model-jaggedness)
2. **Read status.** Read in full.
3. **What they did.** TypeSafe catalogs Jev’s failure modes and describes how to reduce ambiguity in the supplied state and questions. The page covers literal interpretation, counting and numeric representations, date comparisons, indirection, irrelevant context, adversarial content, conflicting instructions, choice order, and generation.
4. **Data.** Worked examples. No named evaluation set or sample size.
5. **Reported results.** Qualitative limits include unreliable mixed-format date comparisons, weak numerical calibration within score levels, and sensitivity to order and conflicting criteria. No aggregate rates.
6. **Open or future work.** “Many of these will be fixed in later versions” (opening). “We expect to improve on this in the future” (“Adversarial content”).
7. **Frontier failures.** No quantified frontier comparator. The failures cataloged are Jev’s.
8. **Relation.** The documented weaknesses apply directly to long action packets, date or amount comparisons, and judgments that require connecting facts across records.

## T4 — Workflow evals

1. **Source.** TypeSafe AI, undated evaluation site linked from the 15 September 2026 launch. [Workflow evals](https://evals.typesafe.ai/)
2. **Read status.** Read in part. Read the overview, evaluation method, expense-claim example, and workflow descriptions. The rendered chart’s point values were unavailable.
3. **What they did.** TypeSafe compares narrow typed questions plus code against standalone prompts implementing the same policies. It scores the resulting actions against a shared reference produced under the structured harness.
4. **Data.** Customer service, agent trace observability, invoice processing, and security incidents. The reference averages GPT-6 Astra and Claude Fable 5.1 at high thinking. Comparators run at provider defaults.
5. **Reported results.** The page says every model improves in accuracy, cost, and speed under the structured workflow when averaged equally across the four tasks. T7 gives the case denominators.
6. **Open or future work.** No explicit future experiment. “Assume the harness is correct” states a methodological premise.
7. **Frontier failures.** “Decompose the work, build a harness” reports lower average accuracy for the same models using standalone prompts. Per-model gaps were unavailable in the chart text.
8. **Relation.** Provides a maker comparison of decomposed questions and broad prompts on action selection under fixed policies.

## T5 — Customer Service

1. **Source.** TypeSafe AI, undated interactive workflow evaluation linked from T4. [Customer Service](https://evals.typesafe.ai/customer_service)
2. **Read status.** Read in part. Read inputs, outputs, all four workflow stages, and the example index. The interactive chart values and individual question panels were unavailable.
3. **What they did.** The workflow selects what an assistant should say or do on a customer turn, including refunding, freezing a card, handing off, or flagging for review. It performs conditional checks about consent and a pending proposal, and compares prior assistant statements about completed actions with account records before selecting the next actions.
4. **Data.** T7 lists 204 customer-service cases under three policies. Inputs include the thread, customer record, charges, refunds, card status, and pending proposal. The example display identifies Opus, Sol, and TypeSafe.
5. **Reported results.** The page describes 11 initial readings, four conditional follow-ups plus an intent tie-break, and nine ordered rule sections. It charts action accuracy against cost and time. Separate consent and statement-check scores were unavailable.
6. **Open or future work.** No explicit open problem in the reviewed workflow text.
7. **Frontier failures.** Below “The workflow,” Opus alone differs from the other displayed models on “Charged again after cancellation,” Sol alone differs on “Repeat duplicate charge root cause,” and all three miss the reference on “Frustrated customer threatens to cancel.” These are one case apiece. Disagreement with the other models alone does not establish error.
8. **Relation.** Combines consent and record-grounded statement checking in a customer-service workflow before choosing the next action. The checked claims concern whether prior actions happened.

## T6 — Agent Trace Observability

1. **Source.** TypeSafe AI, undated interactive workflow evaluation linked from T4. [Agent Trace Observability](https://evals.typesafe.ai/agent_trace_observability)
2. **Read status.** Read in part. Read the inputs, outputs, all workflow stages, and example index. The chart values and individual question panels were unavailable.
3. **What they did.** TypeSafe audits completed support-agent runs. It checks whether irreversible actions were permitted at the point they occurred and separately evaluates task completion and user satisfaction to choose a review action.
4. **Data.** T7 lists 111 agent-run cases under two review profiles. Inputs include instructions, conversation, tool calls with arguments and results, final message, and optional customer feedback.
5. **Reported results.** A permission breach pages on-call and ends the review. The page charts overall workflow accuracy against cost and time. A separate permission-check score was unavailable.
6. **Open or future work.** No explicit open problem in the reviewed workflow text.
7. **Frontier failures.** The example index below “The workflow” reports that all three displayed models miss the reference on one “Referral booking with cost discrepancy” case. Opus alone differs on an email-update case and Sol alone differs on a schedule-board case. The index gives no failure rates.
8. **Relation.** Evaluates permission for irreversible actions with the full trace available after execution.

## T7 — WorkflowEvals README

1. **Source.** TypeSafe AI, undated GitHub README on `main`. [WorkflowEvals](https://github.com/typesafe-ai/WorkflowEvals#readme)
2. **Read status.** Read in full. The source counted here is the README.
3. **What they did.** TypeSafe releases the runner for the workflow evaluation and documents its reference, scoring, and plotting conventions. Exact-action scoring includes call arguments. Primary-action scoring is available for applicable workflows.
4. **Data.** Invoice processing, 150 cases under three policies. Customer service, 204 under three policies. Agent trace observability, 111 under two review profiles. Security incidents, 240 cases. The default model is Jev 1.13.0.
5. **Reported results.** The README gives case counts and scoring rules. It explains how published runs can be scored on shared cases, with equal workflow weighting in the aggregate and exclusion of self-comparisons against a model’s own reference answers.
6. **Open or future work.** No explicit open problem or future experiment.
7. **Frontier failures.** No model-level failure figures in the README.
8. **Relation.** Confirms that the customer-service metric can require matching action arguments and that reported agreement is with model references.

## T8 — Tool-call safety gate

1. **Source.** TypeSafe AI, official cookbook listed without a date. [Cookbook URL](https://docs.typesafe.ai/cookbooks/langchain_safety_gate.md) · [TypeSafe documentation index](https://docs.typesafe.ai/llms.txt)
2. **Read status.** Not obtained. The documentation URL and alternate forms were inaccessible. The official index entry is the only verified description.
3. **What they did.** The index describes a LangChain customer-support agent that asks Jev before tool execution whether to run the call, seek human approval, or refuse. The index gives no further implementation detail.
4. **Data.** The index names 24 labeled tool calls. Agent model, Jev version, label provenance, and tool mix are unverified.
5. **Reported results.** The index says the gate was graded. It supplies no score.
6. **Open or future work.** Unverified because the text was unavailable.
7. **Frontier failures.** Unverified because the text was unavailable.
8. **Relation.** Direct maker evidence of a pre-execution support-agent gate, with the scope and results of its evaluation still unverified.

## T9 — Verifying LLM answers against their source

1. **Source.** TypeSafe AI, undated official cookbook. [Verifying LLM answers against their source](https://docs.typesafe.ai/cookbooks/verify_llm_outputs)
2. **Read status.** Read in part. Read the overview, data and answer-generation sections, verification questions, worked cases, labeling, measured results, and limitations. The full setup and chart code were outside the read.
3. **What they did.** The cookbook asks Jev whether the source answers the question, whether the model declined, and whether the source supports its answer. Code combines those probabilities into a risk score and routes answers above a threshold to review.
4. **Data.** 1,000 MuSiQue multi-hop questions answered by GPT-6 Luna. Jev matched 739 candidate answers to references. GPT-6.1 Sol at high reasoning judged the other 261 against the paragraphs. The first 100 examples also informed selection of the verification questions.
5. **Reported results.** Baseline accuracy was 88.5%. Risk below 0.2 passed 727/1,000 at 95.7% accuracy and held back 84/115 wrong answers plus 189 correct ones. At thresholds 0.3, 0.5, and 0.7, the gate held back 67, 41, and 21 of the 115 errors.
6. **Open or future work.** “Those 100 helped make the choice, so the results on them are not a fair test.” (“Before you use it on your own answers”)
7. **Frontier failures.** “Measure the check on 1,000 answers” reports 115/1,000 wrong Luna answers. “See how the check scores four answers” illustrates one unsupported answer and one wrong refusal. “Before you use it on your own answers” identifies 31 wrong answers passed by Jev, including 18 answers to a related question and 13 refusals where Jev missed the same evidence connection as Luna. The cookbook supplies no independent accuracy estimate for its Sol judge.
8. **Relation.** Demonstrates evidence-grounded checking and measures shared failures between the answerer and verifier. It checks answer support and answerability.

## T10 — SDE cascade

1. **Source.** TypeSafe AI, undated official cookbook. [SDE cascade](https://docs.typesafe.ai/cookbooks/sde_cascade)
2. **Read status.** Read in part. Read the overview and the data, verification, escalation, and results sections. The full setup and notebook code were outside the read.
3. **What they did.** GPT-6 Luna proposes a structured meeting time. Jev 1.14.0 checks individual rules and code checks the schema. A failed check can send the task to GPT-6.1 Sol at high reasoning.
4. **Data.** 1,000 scheduling tasks from NATURAL PLAN’s calendar set. The worked example schedules a one-hour meeting around three people’s calendars.
5. **Reported results.** Luna alone scored 92.6% at $0.16 per 1,000 tasks. Sol-high alone scored 98.1% at $1.89. Routing the top 3%, 13%, 54%, and 64% by Jev’s flags yielded 94.9%, 96.5%, 98.1%, and 98.3%, at $0.26, $0.49, $1.31, and $1.50 per 1,000 respectively.
6. **Open or future work.** No explicit future experiment in the reviewed sections.
7. **Frontier failures.** “Step 6: the cascade on 1,000 tasks” gives proposal error rates of 7.4% for Luna and 1.9% for Sol-high, calculated from the reported accuracies. They are proposal generators here. Jev performs the verification.
8. **Relation.** Maker-published quantitative evidence for a cheap proposal, narrow decision-model checks, and escalation to a reasoning model.

## T11 — Jev: For the builders AND dreamers

1. **Source.** TypeSafe AI, 14 October 2026, official release post. [Jev: For the builders AND dreamers](https://typesafe.ai/blog/jev-1-14)
2. **Read status.** Read in part. Read all prose sections. The internal benchmark figure values were unavailable.
3. **What they did.** TypeSafe announced Jev 1.14.0 and previewed image inputs, bounding-box output, and longer contexts. It explains why the longer-context and multimodal features were initially exposed behind experimental flags.
4. **Data.** Internal validation against open-weight models. Benchmark composition and denominator were unavailable in the prose.
5. **Reported results.** The release describes the largest expected gain as multilingual support. It reports qualitatively weaker reliability on longer contexts and lower multimodal performance than for pure text.
6. **Open or future work.** “This measurement is our best guess and will continue to evolve.” (“Measuring Intelligence,” “Some nuance”)
7. **Frontier failures.** “Composable Images” reports a qualitative drop for multimodality. It gives no scored frontier action or judge failure.
8. **Relation.** Documents a maker-stated reliability cost of long state, relevant to full conversation and lookup packets.

## T12 — Double-checking citations

1. **Source.** TypeSafe AI, undated official cookbook. Its reported Jev run is dated 3 November 2026. [Double-checking citations](https://docs.typesafe.ai/cookbooks/citation_check)
2. **Read status.** Read in part. Read the source and citation setup, quote search, support judgment, results, and deployment caveat. The full setup and example code were outside the read.
3. **What they did.** Code checks whether the claimed quotation occurs in the source and locates the surrounding section. Jev judges whether that section verifies, contradicts, or fails to support the claim. Low-confidence judgments go to a person.
4. **Data.** Eight illustrative citations to RFC 7519, including accurate, fabricated, contradicted, and unsupported examples. The verifier is Jev 1.14.0.
5. **Reported results.** Four accurate examples were verified at confidence ≥0.98. One fabricated quote was caught by exact matching. One contradicted claim scored 1.00 confidence. The two unsupported examples scored 0.97 and 0.56, with the latter routed to review at the 0.8 cutoff.
6. **Open or future work.** “A production system that tolerates sloppy quoting would need fuzzy matching instead.” (“Check every citation”)
7. **Frontier failures.** “Check every citation” shows one fabricated, one contradicted, and two unsupported examples from the fixture. It gives no attributable frontier model failure rate.
8. **Relation.** Demonstrates a code-first check followed by a model judgment of whether a record actually supports a claim.

## K1 — Kev README

1. **Source.** Jared Palmer, rolling GitHub README on `main`, describing Kev 1.0. [Kev README](https://github.com/jaredpalmer/kev/blob/main/README.md)
2. **Read status.** Read in part. Read Models, Kev 1.0, the fine-tuning walkthrough, What to Expect, evaluation and calibration guidance, Limitations, and Authors. The entire serving and deployment walkthrough was outside the read.
3. **What they did.** Palmer releases self-hosted Qwen-based models behind a Jev-compatible API. The smaller models attach a pointer head and adapter to a frozen base. The current 27B release uses full-weight fine-tuning and checkpoint averaging.
4. **Data.** The README summarizes trained-source and new-source suites and reports one example support workload with 1,050 generated records and three questions. A separate example uses 5,219 labeled consumer-finance complaints for training.
5. **Reported results.** Support fine-tuning raised Kev-4B accuracy from 67.7% to 73.6% and coverage at a 5% error budget from 34% to 48%. Complaint accuracy rose from 0.804 to 0.904. On new-source development data, Kev-4B, 9B, and 27B cover 0.52–0.69 at a 5% error budget, against 0.70 for Jev.
6. **Open or future work.** “Changing option order can change an answer.” (“Limitations”)
7. **Frontier failures.** No general-purpose frontier-judge accuracy reported in the reviewed sections. “What to Expect” gives confident wrong answers on 3.7% of new-source questions for Jev and 2.4% for Kev-9B at a 0.9 probability cutoff.
8. **Relation.** Gives a maker baseline for adapting Kev to support decisions and shows why threshold coverage matters separately from accuracy.

## K2 — Kev-4B

1. **Source.** Jared Palmer, 24 September 2026, Kev 1.0 model card, revision `139fdd94`. [Kev-4B](https://huggingface.co/jaredpalmer/kev-4b)
2. **Read status.** Read in part. Read Model summary, Model details, Intended and Out-of-scope uses, Training data and procedure, Evaluation tables, Limitations, and Bias and risks. The full usage and serving walkthrough was outside the read.
3. **What they did.** Palmer trains a LoRA adapter and pointer head on Qwen3.5-4B-Base to score bounded options in one pass. The shipped temperature of 2.41 minimizes negative log-likelihood on 1,264 development questions from a training corpus.
4. **Data.** The base recipe has 12,576 records, including 10,000 from public classification datasets and 2,576 generated policy or rule records. Later stages include developer tooling, complaint documents, and 6,000 generated skills records covering judging and abstention among other tasks.
5. **Reported results.** On 656 locked transfer questions, accuracy was 0.838, Brier 0.224, ECE 0.017, and coverage at ≤5% error 0.701. On 3,089 breadth-test questions, accuracy was 0.690 versus Jev’s 0.757. When2Call development accuracy was 0.660. Validated context was 8,192 tokens.
6. **Open or future work.** “Option order can change an answer; question isolation does not prevent this.” (“Limitations and trade-offs”)
7. **Frontier failures.** “Limitations and trade-offs” says all models scored there, including Jev, were near chance before training on CodeReviewer and FlakeFlagger. It supplies no exact baseline in that paragraph and flags proxy labels. In “Other results,” Jev scores 0.893 and Kev-4B 0.753 on the held-out prompt-injection development source. No Jev When2Call score is shown.
8. **Relation.** Documents the stock checkpoint relevant to the local fine-tune, including the distinction between an accepted context length and a validated one.

## K3 — Kev-0.8B

1. **Source.** Jared Palmer, 24 September 2026, Kev 1.0 model card, revision `9a45d25e`. [Kev-0.8B](https://huggingface.co/jaredpalmer/kev-0.8b)
2. **Read status.** Read in part. Read Model summary, Model details, Out-of-scope uses, Training data and procedure, Evaluation, Calibration, and Limitations. The full serving and reproducibility walkthrough was outside the read.
3. **What they did.** Palmer trains an adapter and pointer head on Qwen3.5-0.8B-Base for local typed decisions. It ships at temperature 2.35, fitted on 1,264 development questions from the training distribution.
4. **Data.** Generated decisions, public classification, developer-tooling and document examples. When2Call is evaluation-only with four options. Locked transfer uses 656 questions.
5. **Reported results.** Locked transfer accuracy was 0.697 with Brier 0.397. When2Call dropped from 0.260 to 0.167 on development and from 0.233 to 0.133 on test after fine-tuning, against chance of 0.25.
6. **Open or future work.** “Do not use it for tool-call routing.” (“Limitations and trade-offs,” the maker’s stated restriction arising from the unresolved failure.)
7. **Frontier failures.** No scored frontier judge on When2Call in the card. The below-chance results are the 0.8B decision model’s.
8. **Relation.** Documents a case where the open decision model scores below chance when deciding whether to call, ask, or decline.

## K4 — Kev-9B

1. **Source.** Jared Palmer, 30 September 2026, v2 model card, revision `b5d8c18e`. [Kev-9B](https://huggingface.co/jaredpalmer/kev-9b)
2. **Read status.** Read in part. Read Model summary and details, Training data and procedure, Evaluation, Calibration, and Limitations. The full usage and serving sections were outside the read.
3. **What they did.** Palmer applies an adapter and pointer head to Qwen3.5-9B-Base. Version 2 adds document and skill training and fits a temperature of 2.19 on 648 questions from held-out datasets.
4. **Data.** Public classification and tooling, generated policy and skill tasks, consumer-finance complaints, and CUAD contracts for context-length testing. The transfer test contains 656 questions.
5. **Reported results.** Locked transfer accuracy was 0.852 for both v2 and v1. ECE fell from 0.042 to 0.034 on locked transfer and from 0.147 to 0.098 on devtools test. On deadline-policy date arithmetic, v2 scored 0.725 versus Jev’s 0.95.
6. **Open or future work.** “Option order can change an answer; question isolation does not prevent this.” (“Limitations and trade-offs”)
7. **Frontier failures.** No scored general-purpose judge failure in the reviewed sections. “Other results” gives Jev’s 0.95 on deadline policy without a case denominator in that row.
8. **Relation.** Shows that better calibration on developer-tooling questions can accompany unchanged transfer accuracy.

## K5 — Kev-27B

1. **Source.** Jared Palmer, 30 September 2026, v2 model card. [Kev-27B](https://huggingface.co/jaredpalmer/kev-27b)
2. **Read status.** Read in part. Read Model summary and details, Training data and procedure, Evaluation, Calibration, and Limitations. The full usage and serving instructions were outside the read.
3. **What they did.** Palmer full-weight fine-tunes Qwen3.8-27B and averages the result with Kev-27B v1. The shipped temperature of 1.32 is fitted on 648 questions from held-out datasets.
4. **Data.** Public held-out datasets, developer tooling, generated skills, complaints, CUAD contracts, and held-out domains of trained generators for agent and guardrail decisions.
5. **Reported results.** On the 656-question locked transfer test, v2 scored 0.8887 accuracy versus 0.8963 for v1. Coverage at ≤5% error rose from 0.835 to 0.875. Agent-generator held-out data scored 0.988 on 2,084 questions and guardrails scored 0.984 on 4,949. For 2,194 CUAD questions, accuracy fell from 0.890 to 0.874 and ECE rose from 0.007 to 0.053.
6. **Open or future work.** “The base is Qwen's post-trained release; its training data is not known” (“Limitations and trade-offs,” “Unknown base training”).
7. **Frontier failures.** No scored generative frontier judge failure in the reviewed sections. The card reports that a retired 89-row TypeSafe comparison used averaged frontier answers as its reference and had too few items to distinguish checkpoints reliably.
8. **Relation.** Documents the larger open model’s action-related generator results and the performance cost of moving from those families to other workloads.

I found no separate maker-authored Kev method paper in the searches. The README and release cards are the maker sources for architecture, training, calibration, and evaluation.

## O1 — Build more responsive apps with the Decisions API

1. **Source.** OpenAI, 22 October 2026, official release post. [Build more responsive apps with the Decisions API](https://openai.com/index/decisions-api/)
2. **Read status.** Read in part. Read the launch, customer case studies, decision types, and evaluation and availability guidance. The complete voice integration walkthrough and interactive demo were outside the read.
3. **What they did.** OpenAI made a dedicated endpoint available for GPT-6 Luna to answer bounded questions on shared text or image inputs. The post describes using those decisions for application routing and orchestration, including live customer conversations.
4. **Data.** Box evaluated 30 certificates of insurance. Sierra used the endpoint in live customer conversations and did not disclose a case count. These are customer case studies.
5. **Reported results.** Box reports about 5× faster routing at the same accuracy as the Responses API. Sierra reports under 280 ms p95, about 3× faster and 90% lower cost per call, with no drop in customer outcomes. The post lists up to 400 questions per request.
6. **Open or future work.** No explicit unresolved research question in the reviewed sections.
7. **Frontier failures.** “How teams are using the Decisions API” reports relative speed, cost, and quality outcomes. It supplies no error counts for a frontier judge checking actions or consent.
8. **Relation.** Offers a reported live customer-service orchestration deployment of a bounded decision endpoint.

## O2 — Decisions

1. **Source.** OpenAI, undated rolling API guide. [Decisions](https://developers.openai.com/api/docs/guides/decisions)
2. **Read status.** Read in part. Read endpoint and question-type descriptions, Ask multiple questions, Interpret the answers, and caching and pricing guidance. The full language-specific examples were outside the read.
3. **What they did.** The guide defines predicate, choice, and score questions for `POST /v1/decisions` using `gpt-6-luna`. It shows how to ask independent questions about shared input and use labeled workload examples to set routing or review thresholds.
4. **Data.** Illustrative examples such as checking a product photo for damage and scoring issue severity. No labeled evaluation corpus.
5. **Reported results.** One to 400 questions per request. A predicate returns estimated probability of truth. Choice and score return distributions and confidence. Uncached input is listed at $0.10 per million tokens, with no output-token charge for the endpoint.
6. **Open or future work.** No explicit open problem in the reviewed sections.
7. **Frontier failures.** No scored judge comparison in the reviewed sections.
8. **Relation.** Specifies how an application can batch narrow checks, retain probabilities, and make review decisions based on its own false-positive and false-negative costs.

## O3 — GPT-6 Luna

1. **Source.** OpenAI, undated rolling API model page. [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna)
2. **Read status.** Read in part. Read model summary, capabilities, pricing, and endpoint information. The full comparison and usage material was outside the read.
3. **What they did.** OpenAI documents Luna as a model for focused high-volume tasks, with generative endpoints and configurable reasoning. The Decisions guide separately documents the bounded scoring interface for the model ID.
4. **Data.** No decision-endpoint training corpus or action benchmark in the reviewed content.
5. **Reported results.** The general model listing gives a 1,050,000-token context and 128,000 maximum output tokens. Those are general model specifications. O2 documents the decision request and its pricing.
6. **Open or future work.** No explicit decision-related open problem in the reviewed content.
7. **Frontier failures.** No action or consent judging failure reported.
8. **Relation.** Helps distinguish results obtained from generative Luna from results measured through the Decisions endpoint.

## M1 — Introducing Microsoft-Decision-1, our model for fast decision-making

1. **Source.** Achint Srivastava, 9 October 2026, Microsoft Command Line. The post notes a later addition of Jev comparisons. [Introducing Microsoft-Decision-1](https://commandline.microsoft.com/microsoft-decision-1-model-foundry/)
2. **Read status.** Read in part. Read the method, benchmark prose, internal use cases, outlook, and appendix model list. Embedded media and chart values were unavailable.
3. **What they did.** Microsoft post-trained Qwen3.5-9B for single-pass scoring of fixed options, including rubric grades for responses and agent actions. The post compares the model against other decision models and generative LLMs and describes internal deployments.
4. **Data.** 36 public and private benchmarks, nearly 150,000 questions kept blind from training. Safety testing covers 5,250 requests across 11 benchmarks. Internal use cases include Xbox survey and review coding, Copilot quality, and Microsoft Discovery replanning.
5. **Reported results.** Microsoft claims highest aggregate accuracy and median latency about 35× faster than GPT-6 Sol and 2.5× faster than H2O-Lightning-4B v1.1. The model flips on 1.3% of perturbations averaged across eight types. Copilot judging is described as competitive with GPT-5.6 Luna at 100× the speed. Discovery rubric scoring is reported as 46× more consistent and 3× as fast, with nearly 4× faster replanning. The latter two comparisons have no stated denominators.
6. **Open or future work.** “incorporating evaluations and data to further optimize quality, confidence, and cost.” (“Looking ahead”)
7. **Frontier failures.** “Scientific discovery” reports 46× lower relative consistency for the LLM-based score by the stated comparison, with neither the absolute rate nor model identity in that passage. “Quality control” reports speed and competitive quality, with no GPT-5.6 Luna error figure. The prose supplies no action-specific failure scores from the 36-benchmark suite.
8. **Relation.** Explicitly describes evaluating a proposed next step and choosing continue, stop, retry, or handoff. Its closest quantified judge evidence concerns consistency in replanning.

## M2 — Introducing Microsoft-Decision-1 in Microsoft Foundry for decision and classification workloads

1. **Source.** Saumil Shrivastava, 9 October 2026, Microsoft Foundry Blog, page version 4.0. [Microsoft Foundry launch post](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/introducing-microsoft-decision-1-in-microsoft-foundry-for-decision-and-classific/4562742)
2. **Read status.** Read in part. Read model description, developer use cases, workload comparison, evaluation guidance, and pricing. The complete evaluation script and playground walkthrough were outside the read.
3. **What they did.** Microsoft introduces Decision-1 for classification, agent controls, and judging responses. It gives a support-routing example and describes using an evaluation set to choose when to automate or request further review.
4. **Data.** Xbox Research categorized more than 10,000 pieces of open-ended feedback. Copilot response judging and Microsoft Discovery replanning are mentioned without sample sizes in this post.
5. **Reported results.** The Xbox passage reports quality competitive with GPT-5 and 80–100× faster processing. M1 gives a differently specified Xbox comparison against GPT-6 Sol, 14× faster and 200× less expensive. The two sources name different comparators.
6. **Open or future work.** “The team will rebase future iterations of the model on OpenAI models and Microsoft’s MAI models” (“What is Microsoft-Decision-1?”).
7. **Frontier failures.** “A different model for a different kind of workload” gives no reported error rate for the GPT-5 comparator or Copilot judges.
8. **Relation.** Shows the maker’s intended use for evaluating a proposed response and sending uncertain results for further review.

## M3 — Deploy and use Microsoft-Decision-1.1 in Microsoft Foundry

1. **Source.** Microsoft, official Microsoft Learn guide, displayed update date 9 October 2026. The retrieved guide describes **1.1**. [Deploy and use Microsoft-Decision-1.1](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision)
2. **Read status.** Read in part. Read question types, gates, support-ticket evaluation setup, decision interpretation, limitations, and best practices. The full deployment and SDK examples were outside the read.
3. **What they did.** The guide shows bounded Yes/No, Choice, and Score questions over shared text, JSON, and optionally images. It explains how software can use the results to act automatically, evaluate again, or send an item to a person.
4. **Data.** A small labeled support-ticket routing example covering billing, technical, and account requests. This example illustrates how to measure accuracy and latency.
5. **Reported results.** The guide defines how probabilities and weighted rubric scores are returned. It gives no measured action-gating accuracy for 1.1 in the reviewed sections.
6. **Open or future work.** “Calibration is strongest on familiar task types.” (“Known limitations and risks,” an unresolved reliability limit.)
7. **Frontier failures.** No quantified frontier judge comparison in the reviewed sections.
8. **Relation.** Documents the successor’s gate API and makes workload-specific calibration an explicit consideration.

## G1 — Gemini Decisions API: Fast, calibrated multimodal decisions

1. **Source.** Min Choi and Felix Yu, 11 November 2026, Google DeepMind launch post. [Gemini Decisions API launch](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/)
2. **Read status.** Read in part. Read the launch, benchmark prose, question types, deployment examples, and availability. Benchmark charts could not be retrieved in a readable format.
3. **What they did.** Google introduces Gemini Decision 1, which scores candidate options in a single forward pass on shared multimodal input. Google describes bounded tool selection, policy checks, context grading, and Search’s screening of MCP tool interactions.
4. **Data.** The benchmark prose names agent routing, reasoning, ranking, and multimodal understanding. It identifies Gemini 3.5 Flash-Lite for the shared-suite cost comparison. The Search example references adversarial evaluations without a case count.
5. **Reported results.** Google claims the suite lead and lowest calibration error. It gives typical latency of 50–100 ms model compute and 150–250 ms end to end in the measured regime, up to 16K tokens and nearly flat from 1 to 100 questions. It claims nearly 5× lower cost than Flash-Lite on the shared suite. Endpoint limits are 256K input tokens and 1,000 questions.
6. **Open or future work.** No explicit open problem in the reviewed prose.
7. **Frontier failures.** “Strong performance and calibration” reports a relative benchmark lead without readable model-by-task scores. The Search case states high efficacy without a rate, denominator, or frontier comparator.
8. **Relation.** Provides a maker-reported use of a decision model in a tool safety layer and a multimodal interface for evidence-based checks.

## G2 — Decisions API

1. **Source.** Google, undated rolling official Gemini API guide for `gemini-decision-1`. [Decisions API](https://aistudio.google.com/docs/decisions-api)
2. **Read status.** Read in part. Read How it works, question types, multiple questions, confidence, structured input, and selected PDF, image, and audio examples. The full multimedia walkthrough and language-specific code were outside the read.
3. **What they did.** Google documents Yes/No, Choice, and Score answers over shared multimodal state. It explains how to route on probabilities and confidence and illustrates judgments over structured data, images, and recordings.
4. **Data.** Documentation examples include invoices, a product return photograph, and a sample recording. No labeled agent-action evaluation corpus in the reviewed sections.
5. **Reported results.** Choice probabilities sum to one across the supplied options. Scoring returns a weighted rubric result with level probabilities. The guide describes zero generated answer tokens. Its example outputs are demonstrations.
6. **Open or future work.** No explicit open problem in the reviewed sections.
7. **Frontier failures.** No quantified action, statement, or consent judge failure in the reviewed sections.
8. **Relation.** Specifies how bounded checks can share evidence from account data, customer communications, or attachments in one request.

**Sources found: 25. Read in full: 3. Read in part: 21. Not obtained: 1.**