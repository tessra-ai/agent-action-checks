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
| EnvSimBench 2605.07247 | full (appendices skimmed; D.3, D.4, E.1 read) | The exact feedback string and the exact state diff, including failure | 167 code-backed tool environments | 7 LLMs given **the tool's source code**; a 4B SFT model | **Failure or no change (n=100):** CM 97–100%. **Medium state changes (n=200):** CM ≤17.5%. **|Δ|≥5:** CM 2.7–12%. **Invented refusals:** 4 of 6 models reject a valid call "using constraints absent from the implementation". | Multi-field state changes are "closer to program execution than to language modeling". Runtime values cannot be predicted. Transfer without the source code needs "separate validation". |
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
- Speculative Actions and Speculate-with-Memory predict read-only calls only, at 12.7–38% (counts not given).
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

PART2_PLACEHOLDER
