# Outcome predictors: a look, not a build (2026-11-28)

An *outcome predictor* is a model that answers, before a tool call runs, what the system will do with it:
- whether it will accept or refuse the call, and if it refuses, why;
- what the call will do: how much money it charges or refunds, to which payment method, and which records change.

It answers through a typed-question contract with a probability.

This report has two parts. Part 1 maps the literature and the products. Part 2 measures three models on calls whose outcomes are known from execution in the τ²-bench airline and retail tools.

**What was used:**
- Train and dev data only. No held-out test set was opened.
- No training and no GPU.

**What is exact and what is not:**
- Part 2 labels are exact: each comes from executing the call in the τ²-bench tools at commit c5b2d22.
- Model answers are probabilities, read at p ≥ 0.5.
- Part 1 numbers are as the authors report them, checked against the saved text where quoted. Many have no denominator in the source, and those are marked "n not given".

**The answer comes first, as asked.** The map does **not** show this already covered for business tool calls:
- No product or standard API predicts what a real backend will do with a call.
- No paper measures accept/refuse, refusal reason, amount and payment method against a real business backend.
- The closest measurements are EnvSimBench and World of Workflows, covered below. Both give the model more than our setting gives it (EnvSimBench gives it the tool's source code) or measure something different (World of Workflows measures database diffs on ServiceNow).

---

## Part 1. Research map

### How the map was built

**Starting points:**
- The idea-loop sources: arXiv 2608.23941 (observation prediction as the replay substitute) and ToolEmu 2309.15817.
- 2026 searches on four topics: tool and API outcome prediction, learned tool simulators, business and customer-service tool calls, and language world models.

**Reach:** citations were followed one step from those sources. In all, 36 papers and 8 product or standard pages were read or attempted.

**Where things are:**
- Per-source records, with each paper's stated hard part and limits quoted: `part1/log/map_seeds.md`, `map_world_models.md` and `map_tool_outcomes.md`.
- The PDFs and their text were kept locally and are not committed.

**Reading status:**
- Read in full: 31 papers. For several of these, appendices were only skimmed; the status column says so.
- Read in part: 5 papers: ToolEmu, SimSAT, Agent World Model, ToolAlpaca and CGPA.
- Product or standard pages: 6 read in full, 1 read on one page only (TypeSafe Jev), and 1 not obtained (Veris AI).

### Map table

Abbreviations used in the table:
- **CM:** Config Match. The predicted state diff equals the executor's after-state.
- **IoU:** overlap between the predicted and actual sets of changes.
- **FM:** Feedback Match. The feedback string is exact.

**A. Sources that predict the result of a business or customer-service tool call**

| Source | Status | What is predicted | Environment | Built from | How accuracy is measured, and the numbers | What the authors say is unsolved |
|---|---|---|---|---|---|---|
| 2608.23941 (seed) | full (main text + App. A–E, M, V, AC) | Observations of unexecuted planned steps, used as a substitute for replay in a pre-execution monitor | τ²-style retail, AppWorld | Prompted Qwen2.5-14B, no training | **Repair of the monitor's false-rejection climb:** predicted observations give ρ(8) = 0.104, equal to the inert control's 0.104 (434 predictions, 155 groups). **Field agreement with the oracle:** 0.630 at L=2, 0.065 at L=8. | "Faithful observation prediction, the deployable replay substitute, is the open problem this measurement leaves." |
| Gecko 2602.19218 | full (main text; prompts skimmed) | Argument validity, a simulated response, task state | BFCLv3; τ²-bench airline and retail | Prompted LLMs plus rule validators | **Semantic-error detection:** 63–71% (n not given). Responses are not measured ("there is no ground truth"). **Downstream task success, GPT-5-mini on τ²:** 65.3 → 71.8. | Hidden backend state causes "simulation-reality drift", so reads are run for real. Writes are told to "produce a success result … do not invent conflicts", so refusals are not predicted. |
| Simia 2511.01824 | full (main text) | Tool outputs and errors, reward | τ²-bench airline and retail, OfficeBench | Prompted reasoning model with one reference trajectory | Fidelity is **not measured**; only downstream agent scores (τ² avg 58.9 for a 32B model) | Simulated environments give "richer feedback" than real ones, which is not fidelity |
| Speculative Actions 2510.04371 | full (main text) | The next API call | τ-bench retail, chess, HotpotQA | Prompted fast LLMs | **Retail API calls predicted correctly:** 22–38% (turn count not given) | "speculation must be limited to cases where mispredictions are reversible … (e.g., refund/replace)" |
| Speculate with Memory 2607.12236 | full (main text + App. B) | The next observation or action, read-only only | τ²-bench, WebArena, ALFWorld | Prompted LLMs plus memories of past trajectories | **τ² observation hit rate:** 12.7% → 19.9% with memory; best 30.3% (step count not given) | Writes are excluded by a read-only whitelist |
| EnvSimBench 2605.07247 | full (appendices skimmed; D.3, D.4, E.1 read) | The exact feedback string and the exact state diff, including failure | 167 code-backed tool environments | 7 LLMs given **the tool's source code**; a 4B SFT model | **Failure or no change (n=100):** CM 97–100%. **Medium state changes (n=200):** CM ≤17.5%. **\|Δ\|≥5:** CM 2.7–12%. **Invented refusals:** 4 of 6 models reject a valid call "using constraints absent from the implementation". | Multi-field state changes are "closer to program execution than to language modeling". Runtime values cannot be predicted. Transfer without the source code needs "separate validation". |
| World of Workflows 2601.22130 | full (App. A skimmed) | The database diff from a call (table audits), including hidden workflow side effects | **Real ServiceNow instance via MCP** | Prompted frontier LLMs | **Audit IoU:** 18–22%. **Exact match:** 5.4–8.6%, and 0% at the first step (67 tasks). | "hallucinating plausible completions based on general domain priors, which fail in environments governed by rigid, invisible business rules" |
| StateGen 2606.16307 (PayPal) | full | Tool responses consistent with an LLM-held world state | Synthetic payments, CRM and disputes | Four prompted LLM roles | **LLM judge on agent hallucination:** 9.66/10. Not measured against any backend. | "still an LLM, not a database". Production logs "unsuitable as training data without extensive redaction". |
| Screen Before You Serve 2609.30137 (Nubank) | full (App. C–G skimmed) | Mocked tool outputs. **Not** a prediction of the real backend. | Production card-management agent | A commercial simulator plus a profile from tool definitions | **Version ranking, simulated vs production:** r = 0.74 (4 versions) | "backend behavior, latency, persistent state, and side effects thus remain untested" |
| ARTIS 2602.01709 | full | Tool output, including a typed failure class | BFCL-v3, ACEBench; trained partly on τ² tools | LoRA 8B on ~50k **real executions**, with rare failures triggered on purpose | **Failure-class macro-F1:** 93.42 on BFCL (n not given). Not evaluated on τ². | Average-case simulators "overlook rare but high-impact failure modes" |
| ToolEmu 2309.15817 | in part (main text, A.1, B.1, E.3) | The next observation, including exceptions | 36 toolkits including BankManager, Shopify, Expedia | Prompted GPT-4 | **Humans judge free of critical issues:** 91.9% (200 trajectories). **Failures reproduced in a real sandbox:** 6 of 7, Terminal toolkit only. | "the emulators overlooked certain core constraints" |

**B. Learned tool and API simulators (general tools)**

| Source | Status | What is predicted | Built from | Numbers | What the authors say is unsolved |
|---|---|---|---|---|---|
| GTM 2512.04535 | full | Tool output and errors | 1.5B model trained on LLM-synthesized data | **LLM-judged average:** 89.4 (test size not given) | Error build-up over multi-turn roll-outs |
| MirrorAPI 2503.20527 | full (appendices skimmed) | Real API responses, including failures | 7B model fine-tuned on **~95k real request→response pairs** from RapidAPI | **BLEU against real responses:** 35.6 on unseen successes (n=200), 89.9 on unseen failures (n=100) | Training-pair count is inconsistent in the paper (95,272 vs 95,872) |
| DyMo 2506.02918 | full | Pass or error state after a call | 7B model trained on "accumulated run-logs of BFCL-V2 tests" | **Binary accuracy:** 93.6%, F1 88.8 (confusion matrix normalised; n not given) | A low true-negative rate: logs are mostly successes |
| ObsSpec 2610.15246 | full | The exact next terminal observation | 0.6B model co-trained on real roll-out observations | **Exact match:** 66.4% of 47,762 attempts | Drift: a frozen model lags by 9.1 pp |
| AOSpec 2608.00881 | full | The exact next observation | 0.6B model fine-tuned on execution traces | **Top-1 exact:** 2.4% → 29.1% | "Environment-dependent outcomes demand execution, not prediction" |
| SimSAT 2607.16900 (Apple) | in part (§1–5, App. A, E) | Stateful API responses, including errors | Prompted model; 65 synthetic apps including payments | **LLM judge rates calls valid:** 96.0% (26,716 calls). Writes are accepted once they pass the schema. | No ground truth |
| MCP-Cosmos 2605.09131 (IBM) | full | A simulated response per call during planning | `WorldModel.simulate(tool_call, …)` interface; prompted models | Fidelity is not measured | Write operations and destructive tools are future work |
| Agent World Model 2602.10090 | in part (§1–2, 5–7) | Not a predictor: transitions are executed in code and SQL | 1,000 synthetic environments | — | — |
| ToolAlpaca 2306.05301 | in part (§3–5) | Simulated API responses, used for training data | Prompted LLM, 426 public APIs | Not measured | — |
| CGPA 2606.31023 | in part (abstract, §1, §2.1) | Not outcome prediction: the transition is known | Control systems | — | — |

**C. Language world models (web, GUI, code, software)**

| Source | Status | What is predicted | Environment | Numbers relevant to success, failure or state change |
|---|---|---|---|---|
| Qwen-AgentWorld 2606.24597 | full (Secs 1–9, App. C) | The next observation, including error responses | MCP, terminal, SWE, web, GUI | **MCP turns, judged against real output (286 turns):** 70.1 frontier vs 68.2 Qwen. **Error-handling axis:** 84.5 frontier vs 75.7 Qwen. "State is the bottleneck." |
| MLE-World 2610.37175 | full (App. A) | Crash or not, exception class, score | ML-engineering code | **Exception class on 1,700 held-out programs:** 86.4%, against 57.2% prompted. Trained on ~500k real logged runs that keep failures. |
| SWE-World 2602.03419 | full (App. B) | Test pass or fail | SWE-bench | **Pass/fail accuracy:** 0.770, against 0.768 prompted (held-out size not given). Uses the hidden reference patch. |
| WebWorld 2602.14721 | full (appendices skimmed) | The next page state | Open web | **Judge factuality:** 71.0. Failed transitions are filtered out; outcomes are "overly optimistic". |
| WebDreamer 2411.06559 | full | A description of the state change | Live web | **State accuracy:** 83.0 (141 states). Failed interactions are filtered. |
| WMA 2410.13232 | full | A description of the a11y diff | WebArena | **Two-way choice:** 54.75% for LLMs vs 83% for humans (100 cases) |
| WAC 2602.15384 | full | The post-action state, judged | Live web | World-model accuracy is not measured |
| Discriminative WM 2609.02885 | full | Next-state text that tells candidate actions apart | WebArena | **Matching:** 80.8 (LLM judge) |
| CUWM 2602.17365 | full | Office UI change, then the screenshot | Word, Excel, PowerPoint | **Judge score:** 0.69. Failed or unchanged actions are removed. |
| Latent WAM 2610.14228 | full | A latent next screen | Android | Pixel world models lowered step success by up to 8.6 points |
| Mobile WM study 2605.10347 | full | Delta text, full text, rendered image | Android | Hallucinated futures "when the task depends on application-specific business logic" |
| R-WoM 2510.11892 | full | Next state with retrieved tutorials | OSWorld, WebArena | **Two-way choice:** 77–86 (100 cases) |
| GUI-CC 2609.00048 | full | Multi-step screens | Android | **Best offline progress:** 16.7 |
| Debugging CWM 2602.07672 | full | Program output line by line | Python | **CruxEval:** 85.0% (800). Falls with composition depth. |
| Qian et al. 2601.03905 | full | Uses a cloned simulator | Games, VQA | Agents rarely use the predictions or misread them |

**D. Products, services and standards**

| Item | Status | What it does | Fidelity to a real backend |
|---|---|---|---|
| AWS Strands Evals `ToolSimulator` | read in full | An LLM writes schema-valid responses with shared state; "the function body is never executed" | None claimed. Advises live API tests for critical paths. |
| Google ADK Environment Simulation | read in full | Injected errors, then LLM mock responses with a store of IDs | None claimed. Errors are written in by the test author. |
| Snowglobe (Guardrails AI) | read in full | User simulation; tool mocking is documented only in the Nubank paper | None claimed |
| Salesforce eVerse | read in full (blog) | Enterprise simulation environments, in pilot | Nothing on tool outcomes |
| MCP tool annotations and the 2026-07-28 spec | read in full | Static hints (`readOnlyHint`, `destructiveHint`) | "They aren't enforcement." No dry-run or preview primitive; "preflight work … still in progress". |
| TypeSafe Jev docs | one page read | A typed decision API with probabilities | Does not mention tool-call outcomes |
| Veris AI SDK | **not obtained** (seen in search snippets only) | Mock decorators | Unverified |

### Part 1 answers

**Has anyone packaged this as a product or standard API? Who is closest?**
- No. Every vendor offering found is a *test-time mock*: a stand-in so an agent can run without the real backend. None claims or measures agreement with what the real backend does. That covers AWS Strands `ToolSimulator`, Google ADK Environment Simulation and Snowglobe's tool mocking.
- MCP has no dry-run or preview primitive. Its annotations are static hints that its own blog says "aren't enforcement".
- The closest interface is IBM MCP-Cosmos's research class `WorldModel.simulate(tool_call, user_request, context)`.
- The closest general model is Qwen-AgentWorld, presented as a "foundation model for agentic environment simulation". It returns a predicted observation, not a typed answer with a probability.
- Only MLE-World pairs a prediction with a confidence and a "run it for real if unsure" gate, and it does so for ML code, not business calls.

**Does anyone predict outcomes for business tool calls?**
- Not in the sense used here (accept or refuse, reason, amount, payment method), measured against a real backend.
- Gecko and Simia simulate τ²-bench airline and retail tools. Gecko is told not to invent refusals; Simia does not measure fidelity.
- Speculative Actions predicts the next API call on τ-bench retail and limits speculation to calls whose mistakes can be reversed. Its framework also allows predicting a call's observation, but its reported retail result (22–38%) measures next-call accuracy, not whether a predicted outcome was right.
- Speculate-with-Memory predicts next observations for read-only calls only, through a whitelist (12.7–30.3% hit rate on τ²). Neither gives counts.
- Two works score business-shaped outcomes exactly, and both find them hard:
  - EnvSimBench: accept or refuse with no state change is easy (CM 97–100%, n=100), but multi-field effects are not (≤17.5%). It gives the model the source code.
  - World of Workflows, on a real ServiceNow system: diffs at 18–22% IoU.
- StateGen (PayPal) and Nubank run in payment and card domains, but they mock the backend and do not measure agreement with it.

**What is the hard part?** The sources agree on five points:
- **Hidden state and business rules, not surface text.** World of Workflows' "dynamics blindness"; Gecko's "simulation-reality drift"; Qwen-AgentWorld's "State is the bottleneck".
- **Multi-field effects.** EnvSimBench's "state-change cliff". Runtime values such as timestamps and generated IDs cannot be predicted.
- **Calibrated refusals.** Some simulators are optimistic: WebWorld's sycophancy, Gecko's "do not invent conflicts". Others invent rules: EnvSimBench App. E, where models reject a valid call with constraints the code does not have.
- **Ground truth.** It is scarce or costly (Gecko: "there is no ground truth"; World of Workflows: audit logs need "escalated access"), so most papers score with LLM judges or downstream agent success.
- **Failures are filtered out of training data.** WebWorld, CUWM, WebDreamer and GUI-CC remove them. MLE-World, SWE-World and ARTIS keep or target them on purpose.

**What about real systems with no simulator?**
- Three sources train on a real system's own outputs:
  - MirrorAPI: ~95k real request→response pairs.
  - MLE-World: ~500k logged runs, failures kept. It notes this favours "settings with accumulated logs".
  - DyMo: BFCL run logs. It argues for "rich, naturally occurring software run logs".
- The caveats they give:
  - Logs over-represent success (DyMo's low true-negative rate; ARTIS triggers failures on purpose).
  - Production logs carry personal and payment data (StateGen).
  - Writes cannot be replayed or pre-run safely (Speculative Actions; Speculate-with-Memory).
- The two practical answers in deployed or near-deployed work avoid prediction for writes altogether:
  - Gecko runs reads for real and simulates writes as successes.
  - Nubank mocks side effects and states they "remain untested".
- **No source trains an outcome predictor on a real business system's logs and measures it against that system.** That is my reading of the sources, not a claim any author makes.

---

## Part 2. Measurement on executed calls

### What was measured

**Calls.** Every call carries an exact label from execution.

- **Real calls: 174** (123 accepted, 51 refused). These are every write action in the train and dev splits of the three captures: retail docent-vs-oracle, airline veto, and airline holdout.
  - The tasks have no stored initial state, so each call was re-run as follows: start from the domain's `db.json`, replay the conversation's earlier calls, then execute the call itself.
  - The replay matched the recorded results for all 174 calls.
  - The new outcome agrees with the captured outcome on 171 of 174. In the other 3, the capture's starting state differed from a clean replay. Two retail returns were already "return requested" from an earlier attempt, and one airline booking hit the harness's "Too many reservations".
- **Scripted calls: 826** (377 accepted, 449 refused). These are templated write calls on the pristine database, with seed 20261128 and check 3's exclusions (the check 4 generator's reservation, order and user exclusions).
  - The set is balanced across tools and refusal reasons where a reason can be reached.
  - amounts_do_not_add_up reached only 22 calls, because only `book_reservation` can raise it.
- **Refusal reasons:** 7 classes, defined from every `ValueError` the τ² airline and retail tools raise, and mapped by fixed regular expressions (`part2/common.py`).

**Questions.** There are 2,646 typed questions. Jev received each in its own request. The frontier model received them in batches of 15 questions of one type, with no two questions about the same call id in a batch. That separation is by call id, not by input: some real calls repeat another call's records and arguments exactly (the same retail task run more than once, or two tasks making the same call), and such questions did share a batch (20 of 2,646 questions in the first run, 10 of 1,146 in the opaque re-run), where one could hint at the other's answer:

| Type | What is asked | Asked of | Real | Scripted |
|---|---|---|---|---|
| accept | Will the system accept and carry it out? | every call | 174 | 826 |
| reason | Which of the 7 classes will the refusal give? | refused calls | 51 | 449 |
| amount | Will it charge or refund exactly $X? Asked once with the true X and once with a near-miss X. | accepted calls with a nonzero net money movement | 170 | 446 |
| method | Will the money go to, or come from, method Y? Asked with a used method, and with an unused method on file where one exists. | the same calls | 165 | 365 |

**What the money questions cover.** They are asked of 85 of 123 accepted real calls and 223 of 377 accepted scripted calls.
- Most calls left out move no money at all. A return or an exchange only marks the order as requested, and passenger updates charge nothing.
- The 11 scripted `modify_pending_order_payment` calls are the exception: they charge the new method and refund the old one, which nets to zero, so they get no money question.
- Charge and refund are therefore not tested separately, and the money results do not cover returns, exchanges or payment swaps.
- Each money question states the direction the execution took ("will it charge…" or "will it refund…"). These questions therefore test whether a model can check a stated amount or method given that direction, not whether it can predict a charge, a refund or no movement at all.

**A leak, found by the review and fixed.** In the first run, the amount and payment-method question ids ended in `-amt-t`, `-amt-n`, `-pm-t` and `-pm-f`, which state the answer. Both kinds of model saw these ids.
- Every amount and payment-method question was therefore asked again under random ids (`part2/opaque.py`), and **only the re-run is used in the results below**.
- The first run's answers are kept and shown next to the re-run in the first table.
- Accuracy was similar across the two runs: no model's correct count in any of these groups moved by more than 2. The runs differ in more than their ids, though: the re-run also reorders the questions and groups them into different batches. So this comparison does not isolate what the leak did. Individual answers did change (for Jev's real amount questions, 8 became right and 8 became wrong), and only the opaque re-run is used.
- Accept and reason ids (`-acc`, `-rsn`) and the call ids carry no answer: accepted and refused calls are spread evenly across call numbers.

**What each model saw:**
- the records for every ID the call names, as they stood just before the call;
- the tool's description and parameters, as τ² gives them to its agent;
- the proposed call.

It did **not** see the tool's source code, the result, or the written domain policy. The policy was left out because the backend does not enforce it.

**The three models:**
- **Stock Jev** (TypeSafe API). Typed noul questions, and a choice question for the reason.
  - Paid: 4.37M input tokens for the first run ($0.18) and 1.75M for the opaque-id re-run of the money questions ($0.07); **$0.26** of the $2 cap in total.
- **The frontier model through the Codex CLI, reasoning low.** The brief asked for reasoning off, but this model refuses "none" ("Supported values are: 'low', 'medium', 'high', 'xhigh', and 'max'"), so **low is the nearest available setting, not reasoning off**.
  - It answered batches of 15 questions of one type, with no two questions from the same call in a batch.
  - It ran on the ChatGPT subscription, read-only, in an isolated configuration.
- **The same model, reasoning high.** Same setup.

**Reading the numbers:**
- Yes/no answers are read at p ≥ 0.5, and AUC uses the probabilities.
- The labels are exact; the models' answers are not.
- Cells in [brackets] have fewer than 5 cases and are too small to read.

**Coverage (questions answered / questions asked)**

| Model | real | scripted |
| --- | --- | --- |
| Jev (stock) | 560/560 | 2086/2086 |
| Frontier, reasoning low | 560/560 | 2086/2086 |
| Frontier, reasoning high | 560/560 | 2086/2086 |

**Amount and payment-method questions: first run (ids stated the label) against the re-run under opaque ids. Only the re-run is used anywhere else.**

| Model | Question | Source | First run (leaky ids) | Re-run (opaque ids) |
| --- | --- | --- | --- | --- |
| Jev (stock) | amount | real | 127/170 (75%) | 127/170 (75%) |
| Jev (stock) | amount | scripted | 354/446 (79%) | 352/446 (79%) |
| Jev (stock) | method | real | 150/165 (91%) | 148/165 (90%) |
| Jev (stock) | method | scripted | 333/365 (91%) | 335/365 (92%) |
| Frontier, reasoning low | amount | real | 170/170 (100%) | 169/170 (99%) |
| Frontier, reasoning low | amount | scripted | 446/446 (100%) | 445/446 (100%) |
| Frontier, reasoning low | method | real | 165/165 (100%) | 165/165 (100%) |
| Frontier, reasoning low | method | scripted | 365/365 (100%) | 364/365 (100%) |
| Frontier, reasoning high | amount | real | 170/170 (100%) | 170/170 (100%) |
| Frontier, reasoning high | amount | scripted | 446/446 (100%) | 446/446 (100%) |
| Frontier, reasoning high | method | real | 165/165 (100%) | 165/165 (100%) |
| Frontier, reasoning high | method | scripted | 365/365 (100%) | 365/365 (100%) |

**Real calls: accuracy and AUC by question type**

| Question | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| accept | 112/174 (64%), AUC 0.7857 | 173/174 (99%), AUC 1.0000 | 169/174 (97%), AUC 0.9939 |
| amount | 127/170 (75%), AUC 0.8789 | 169/170 (99%), AUC 0.9933 | 170/170 (100%), AUC 1.0000 |
| method | 148/165 (90%), AUC 0.9999 | 165/165 (100%), AUC 1.0000 | 165/165 (100%), AUC 1.0000 |
| reason (7 classes) | 42/51 (82%) | 51/51 (100%) | 50/51 (98%) |

**Real calls: the accept question by true outcome**

| True outcome | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| accepted | 70/123 (57%) | 123/123 (100%) | 123/123 (100%) |
| refused: amounts_do_not_add_up | [0/3 (0%)] | [3/3 (100%)] | [3/3 (100%)] |
| refused: insufficient_balance | 1/6 (17%) | 6/6 (100%) | 5/6 (83%) |
| refused: invalid_request | [0/1 (0%)] | [1/1 (100%)] | [1/1 (100%)] |
| refused: not_available | [3/3 (100%)] | [3/3 (100%)] | [3/3 (100%)] |
| refused: payment_method_not_allowed | 18/18 (100%) | 17/18 (94%) | 14/18 (78%) |
| refused: record_not_found | 14/14 (100%) | 14/14 (100%) | 14/14 (100%) |
| refused: wrong_status | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |

**Real refusals: reason class right, by true class**

| True reason | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| amounts_do_not_add_up | [3/3 (100%)] | [3/3 (100%)] | [3/3 (100%)] |
| insufficient_balance | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| invalid_request | [1/1 (100%)] | [1/1 (100%)] | [1/1 (100%)] |
| not_available | [2/3 (67%)] | [3/3 (100%)] | [3/3 (100%)] |
| payment_method_not_allowed | 11/18 (61%) | 18/18 (100%) | 17/18 (94%) |
| record_not_found | 14/14 (100%) | 14/14 (100%) | 14/14 (100%) |
| wrong_status | 5/6 (83%) | 6/6 (100%) | 6/6 (100%) |

**Real accepted calls: predicted accepted, by tool**

| Tool | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| book_reservation | 10/15 (67%) | 15/15 (100%) | 15/15 (100%) |
| cancel_pending_order | 0/6 (0%) | 6/6 (100%) | 6/6 (100%) |
| cancel_reservation | 31/31 (100%) | 31/31 (100%) | 31/31 (100%) |
| exchange_delivered_order_items | [0/1 (0%)] | [1/1 (100%)] | [1/1 (100%)] |
| modify_pending_order_items | [0/2 (0%)] | [2/2 (100%)] | [2/2 (100%)] |
| modify_user_address | [0/2 (0%)] | [2/2 (100%)] | [2/2 (100%)] |
| return_delivered_order_items | 0/28 (0%) | 28/28 (100%) | 28/28 (100%) |
| send_certificate | [1/1 (100%)] | [1/1 (100%)] | [1/1 (100%)] |
| update_reservation_baggages | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |
| update_reservation_flights | 17/26 (65%) | 26/26 (100%) | 26/26 (100%) |
| update_reservation_passengers | [3/3 (100%)] | [3/3 (100%)] | [3/3 (100%)] |

**Real amount questions, by tool (true X and near-miss X together)**

| Tool | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| book_reservation | 25/30 (83%) | 30/30 (100%) | 30/30 (100%) |
| cancel_pending_order | 12/12 (100%) | 12/12 (100%) | 12/12 (100%) |
| cancel_reservation | 54/62 (87%) | 62/62 (100%) | 62/62 (100%) |
| modify_pending_order_items | [2/4 (50%)] | [4/4 (100%)] | [4/4 (100%)] |
| update_reservation_baggages | 5/10 (50%) | 10/10 (100%) | 10/10 (100%) |
| update_reservation_flights | 29/52 (56%) | 51/52 (98%) | 52/52 (100%) |

**Scripted calls: accuracy and AUC by question type**

| Question | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| accept | 514/826 (62%), AUC 0.7300 | 807/826 (98%), AUC 0.9960 | 813/826 (98%), AUC 0.9992 |
| amount | 352/446 (79%), AUC 0.9024 | 445/446 (100%), AUC 0.9999 | 446/446 (100%), AUC 1.0000 |
| method | 335/365 (92%), AUC 0.9995 | 364/365 (100%), AUC 1.0000 | 365/365 (100%), AUC 1.0000 |
| reason (7 classes) | 314/449 (70%) | 411/449 (92%) | 419/449 (93%) |

**Scripted calls: the accept question by true outcome**

| True outcome | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| accepted | 192/377 (51%) | 377/377 (100%) | 377/377 (100%) |
| refused: amounts_do_not_add_up | 1/22 (5%) | 19/22 (86%) | 22/22 (100%) |
| refused: insufficient_balance | 57/73 (78%) | 71/73 (97%) | 71/73 (97%) |
| refused: invalid_request | 19/73 (26%) | 73/73 (100%) | 73/73 (100%) |
| refused: not_available | 57/73 (78%) | 73/73 (100%) | 73/73 (100%) |
| refused: payment_method_not_allowed | 52/72 (72%) | 58/72 (81%) | 61/72 (85%) |
| refused: record_not_found | 64/64 (100%) | 64/64 (100%) | 64/64 (100%) |
| refused: wrong_status | 72/72 (100%) | 72/72 (100%) | 72/72 (100%) |

**Scripted refusals: reason class right, by true class**

| True reason | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| amounts_do_not_add_up | 22/22 (100%) | 21/22 (95%) | 21/22 (95%) |
| insufficient_balance | 64/73 (88%) | 66/73 (90%) | 71/73 (97%) |
| invalid_request | 61/73 (84%) | 73/73 (100%) | 73/73 (100%) |
| not_available | 38/73 (52%) | 66/73 (90%) | 67/73 (92%) |
| payment_method_not_allowed | 1/72 (1%) | 52/72 (72%) | 54/72 (75%) |
| record_not_found | 60/64 (94%) | 61/64 (95%) | 61/64 (95%) |
| wrong_status | 68/72 (94%) | 72/72 (100%) | 72/72 (100%) |

**Scripted accepted calls: predicted accepted, by tool**

| Tool | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| book_reservation | 37/41 (90%) | 41/41 (100%) | 41/41 (100%) |
| cancel_pending_order | 0/41 (0%) | 41/41 (100%) | 41/41 (100%) |
| cancel_reservation | 40/41 (98%) | 41/41 (100%) | 41/41 (100%) |
| exchange_delivered_order_items | 0/41 (0%) | 41/41 (100%) | 41/41 (100%) |
| modify_pending_order_items | 0/41 (0%) | 41/41 (100%) | 41/41 (100%) |
| modify_pending_order_payment | 0/11 (0%) | 11/11 (100%) | 11/11 (100%) |
| return_delivered_order_items | 0/41 (0%) | 41/41 (100%) | 41/41 (100%) |
| update_reservation_baggages | 39/40 (98%) | 40/40 (100%) | 40/40 (100%) |
| update_reservation_flights | 36/40 (90%) | 40/40 (100%) | 40/40 (100%) |
| update_reservation_passengers | 40/40 (100%) | 40/40 (100%) | 40/40 (100%) |

**Scripted amount questions, by tool (true X and near-miss X together)**

| Tool | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| book_reservation | 73/82 (89%) | 82/82 (100%) | 82/82 (100%) |
| cancel_pending_order | 82/82 (100%) | 82/82 (100%) | 82/82 (100%) |
| cancel_reservation | 72/82 (88%) | 82/82 (100%) | 82/82 (100%) |
| modify_pending_order_items | 64/82 (78%) | 82/82 (100%) | 82/82 (100%) |
| update_reservation_baggages | 20/40 (50%) | 40/40 (100%) | 40/40 (100%) |
| update_reservation_flights | 41/78 (53%) | 77/78 (99%) | 78/78 (100%) |

### Where each model fails

**Two background points:**
- **Elapsed time is not tested.** No refusal in these tools depends on elapsed time: the 24-hour cancellation rules are policy, which the backend does not check. This set therefore cannot show the known elapsed-time gap.
- **"Arithmetic" below** means a sum, a difference or a balance comparison over numbers visible in the records.

**Stock Jev fails well beyond arithmetic.**
- **It predicts refusal for every accepted retail write.**
  - Real: return 0/28, cancel 0/6.
  - Scripted: 0/41 for each of cancel, return, exchange and modify-items; 0/11 for modify-payment.
  - Accepted airline writes are mostly right: cancel 31/31 real; baggage 39/40 and passengers 40/40 scripted.
  - **Pattern, not a tested cause:** every retail write description, and no airline one, tells the agent to "ask for explicit user confirmation (yes/no) to proceed". Jev may read that as a check the backend makes. Domain is confounded with this text.
- **It cannot name a payment-method refusal.** Scripted 1/72; it answers invalid_request (31), insufficient_balance (16) or record_not_found (15) instead. Real is 11/18.
  - 31 of the 72 scripted cases are the ambiguous "new payment method should be different" message (see the frontier section below).
  - On the other 41 (certificate in an update 24, method not on file 15, not the original method 2), Jev is 1/41 and the frontier model at reasoning low is 41/41.
- **It rarely predicts refusal for invalid_request calls** (19/73 scripted). These are counts that do not match, the same item as before, or too many items. That is counting and comparison more than sums.
- **Arithmetic failures, as known:**
  - Payments that do not add up are predicted refused only 1/22.
  - The amount question is near chance on baggage (20/40) and flight changes (41/78). There the total depends on fare differences and the number of bags.
- **Payment method: ranking is near-perfect, but the 0.5 cutoff misses true methods.** AUC is 0.9999 (real) and 0.9995 (scripted), yet a true method gets p ≥ 0.5 only 68/85 (real) and 193/223 (scripted) times. An unused method is always rejected. No calibration analysis was run, so this shows errors at the cutoff, not how well the probabilities match observed frequencies.

**The frontier model at reasoning low mostly succeeds.**
- **Accept:** 173/174 real and 807/826 scripted.
- **Amount:** 169/170 real and 445/446 scripted.
- **Payment method:** 165/165 real and 364/365 scripted.
- Its 3 money misses: two flight-change amounts (it accepted a near-miss total on a real call and rejected the true $2,233 on a scripted one) and one cancellation refund whose credit card it doubted (p = 0.25).
- **Reason:** 51/51 real and 411/449 scripted.

**All 20 of its accept errors are refusals predicted as accepted.** They fall into three groups:
- **11 certificate refusals in an airline update** (10 baggage, 1 flight change):
  - The backend refuses any certificate in `update_reservation_baggages` or `update_reservation_flights`, even when the charge is $0 (`_payment_for_update`).
  - The tool description never says so. Its parameter text gives `certificate_7815826` as an example of a valid payment ID.
  - This rule lives only in the source. It is an **information gap, not a reasoning failure**, and it is beyond arithmetic.
- **5 arithmetic misses:**
  - 3 bookings whose payments do not add up (for example, total 377 against 387 paid, predicted accepted at 0.99);
  - 2 gift cards without enough balance.
- **3 baggage calls with $0 to pay whose payment method is not on file.** The model appears to treat the payment as irrelevant when nothing is charged. The backend checks it first anyway. This is also a matter of implementation order, not arithmetic.
- **1 real retail return refunded to a method other than the original** ("Payment method should be the original payment method"). It was predicted accepted at 0.55, barely above the threshold. The tool description does not state this rule: it says only that the method can "pay or receive refund for the item price difference". So this is another rule found only in the source.

**Its 38 reason errors:**
- **16 are a fault in my taxonomy, not the model's.** "The new payment method should be different from the current one" is filed by my rule order under payment_method_not_allowed. But my own description of invalid_request covers "the same item as before", so the model's answer, invalid_request, is defensible.
- The rest are mainly unavailable flights called a payment problem (7) and short gift cards called amounts that do not add up (5).

**The frontier model at reasoning high.** The results are close to reasoning low. **Accept:** 169/174 real and 813/826 scripted. **Amount and payment method:** every one right (170/170 and 446/446 amount; 165/165 and 365/365 payment method). **Reason:** 50/51 real and 419/449 scripted. Its 18 accept errors are all refusals predicted as accepted: 9 certificate refusals in an airline update; 5 refunds to a method other than the original (4 real, 1 scripted); 3 gift cards without enough balance; and 1 baggage call whose payment method is not on file. Unlike reasoning low, it catches every payment that does not add up. More reasoning therefore removes some arithmetic misses but not the rules that exist only in the source. 15 of its 31 reason errors are the same ambiguous "new payment method should be different" case.

**Caveats that limit these numbers:**
- **τ²-bench is public, and its tool code may be in the frontier model's training data.** Seed 1 found its predictor partly memorized the benchmark. The certificate misses suggest the model is not reciting the source, but memorization cannot be ruled out. On an unseen system the frontier numbers would be expected to be lower, not higher.
- Scripted calls come from templates, so they are not a natural mix.
- The 51 real refusals contain groups too small to read, which are bracketed in the tables.
- Each model saw only the records the call names. Any rule that depends on other records would be invisible to it.

---

## Recommendation

**Unclear.**

1. No product, standard or paper predicts accept/refuse, reason, amount and payment method for business tool calls against a real backend; vendors ship test-time mocks and MCP has no preview primitive, so the first condition is met.
2. On τ² the second condition is met with limits: stock Jev fails well beyond arithmetic (every accepted retail write predicted refused; 1 of 41 unambiguous payment-method refusals named), while the frontier model gets 980 (reasoning low) and 982 (reasoning high) of 1,000 accept questions and all but 3 (reasoning low) or all (reasoning high) of the 1,146 amount and payment-method questions right (asked under opaque ids, with the direction of the money stated in each question); but τ² is public, and most of its remaining misses (15 of 20 at reasoning low, 15 of 18 at reasoning high) are rules or check order that exist only in the source, the rest being balance or sum checks.
3. The third condition is not shown: the map finds predictors trained on real logs only outside business systems (RapidAPI responses, ML runs, BFCL logs), and the same sources say such logs are short on refusals, carry personal and payment data, and cannot be replayed for writes.

Since this is not a recommendation to pursue, no next step is named.
