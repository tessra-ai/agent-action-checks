# Map: tool-outcome / API-response prediction, learned tool simulators, business tool calls, products

Scope of this log (subagent "tool outcomes"): (1) models that predict a tool's return value, error/refusal or
state change before the call runs, including API/tool simulators and LLM "environment models"; (2) simulators
learned from interaction logs; (3) business / customer-service tool calls, including τ/τ²-bench-derived
simulators; (4) vendor products, services and standards. Focus 2025–2026. Prepared 2026-11-28.

Reading method: arXiv PDFs saved under `part1/papers/<arxiv-id>/<id>v<N>.pdf`, converted with
`pdftotext -layout` to `<id>v<N>.txt` in the same folder. I read whitespace-squeezed copies of those text files.
Two-column layouts interleave in the text, so some table cells had to be reconstructed by eye; where a number
comes only from a figure (no number in the text), I say so and do not report it.

---

## 1. Table of sources

### 1a. Primary reads (10)

| # | arXiv id | Title (short) | Status | Environment | What is predicted |
|---|---|---|---|---|---|
| P1 | 2602.19218v2 | Gecko: stateful simulation env for refining tool calls (ANU / CAMEL-AI / Eigent) | Read in full (appendix prompts skimmed) | BFCLv3; **τ²-bench airline + retail** | Argument validity (error / no error), simulated return value, estimated task state, task success |
| P2 | 2512.04535v2 | GTM: Simulating the World of Tools (Fudan / Zhongguancun Acad.) | Read in full | 20k+ synthetic tools (finance, retail, etc.); search, retrieval, CUDA validator | Tool return value; error messages for bad inputs; compile/runtime error and runtime for CUDA |
| P3 | 2605.07247v2 | EnvSimBench: evaluating LLM-based environment simulation (BUPT et al.), ICLR 2027 | Read in full (appendices A–L skimmed; D.3, D.4, E.1, K read) | 167 code-backed tool environments (from EnvScaler) | Feedback string + exact state diff (Config Match), incl. success vs failure |
| P4 | 2511.01824v1 | Simia: Simulating Environments with Reasoning Models for Agent Training (UW / Microsoft) | Read in full (appendix prompts skimmed) | **τ²-bench airline + retail**, OfficeBench, AgentBench | Tool outputs and error messages (prompted LLM), plus reward |
| P5 | 2503.20527v1 | StableToolBench-MirrorAPI: mirrors of 7,000+ real APIs (Tsinghua et al.) | Read in full (appendices skimmed) | RapidAPI real APIs (49 categories) | Real API response text, incl. failure responses |
| P6 | 2607.16900v3 | Simulate to Generalize / SimSAT (Apple) | Read in part: §1–5 and App. A, E in full; App. B–D, F–H skimmed | 65 synthetic stateful apps (incl. Finance & Payments, E-commerce, Travel); eval AppWorld, OfficeBench | Stateful API responses (incl. error object) |
| P7 | 2602.01709v3 | ARTIS: risk-aware test-time scaling via iterative simulation (Huawei / HIT / SJTU), NeurIPS 2026 | Read in full (App. B, D–G, L–M skimmed) | BFCL-v3 multi-turn, ACEBench; simulator trained on 524 tools incl. τ²-bench tools | Tool output incl. typed failure messages; failure-class detection |
| P8 | 2610.15246v1 | ObsSpec: observation speculation for agentic RL (UCSC / ByteDance) | Read in full (App. A–C tables skimmed) | Terminal sandbox (Endless Terminals), tool-integrated math | Exact next observation (stdout/stderr) |
| P9 | 2606.16307v1 | StateGen: state-grounded multi-agent synthetic data (PayPal AI) | Read in full | Payments / CRM / disputes customer-service corpora (production-shaped, synthetic) | Tool responses consistent with an LLM-maintained world state |
| P10 | 2605.09131v1 | MCP-Cosmos: world-model-augmented agents in MCP (IBM) | Read in full | MCP-Bench live MCP servers (24 tasks) | Simulated tool response per call during planning |

### 1b. Citations followed one step (6)

| # | arXiv id | Title (short) | Followed from | Status | Environment | What is predicted |
|---|---|---|---|---|---|---|
| F1 | 2506.02918v2 | DyMo: World Modelling Improves Language Model Agents (Edinburgh / Cohere) | ARTIS [18] | Read in full (App. A examples skimmed) | BFCL-V2 | Next state after a call; framed as pass vs error |
| F2 | 2510.04371v2 | Speculative Actions (Columbia) | ObsSpec, Speculate-with-Memory | Read in full main text; App. A, C skimmed, B.1 read | Chess, **τ-bench retail**, HotpotQA, OS tuning | Next API call (and in HotpotQA the API's content) |
| F3 | 2607.12236v1 | Speculate with Memory (Salesforce Research) | ObsSpec | Read in full main text + App. B; App. A, C skimmed | WebArena, VWA, ALFWorld, PDDL, **τ²-bench retail+airline**, HotpotQA | Next observation and/or next action, using memory of past trajectories |
| F4 | 2609.30137v2 | Screen Before You Serve: simulation for production CX agents (Nubank + Guardrails AI) | Found via vendor search (Snowglobe) | Read in full (App. C–G skimmed) | **Nubank card delivery / card management** production agent | Mocked tool outputs at the tool boundary (not predictions of the real backend) |
| F5 | 2602.10090v3 | Agent World Model (AWM): infinity synthetic environments (UNC / Snowflake), ICML 2026 | MCP-Cosmos [6], SimSAT | Read in part: §1–2, §5–7, limitations; §3–4 skimmed; appendices not read | 1,000 code+SQL-backed synthetic environments; eval τ²-bench, BFCLv3, MCP-Universe | Not a predictor: code-executed transitions; compares to an LLM-simulated environment |
| F6 | 2309.15817v2 | ToolEmu: Identifying risks of LM agents with an LM-emulated sandbox (Toronto / Stanford), ICLR 2024 | Cited by EnvSimBench, MirrorAPI, Gecko | Read in part: §3, §4.1–4.3, limitations (pre-2025, kept as the base reference) | 36 toolkits incl. banking/payment-style tools | Emulated tool output + sandbox state |

### 1c. Products, services, standards (pages read)

| Item | Owner | Status | What it does |
|---|---|---|---|
| Strands Evals `ToolSimulator` (docs page + launch blog, 2026-04-20) | AWS / Strands Agents | Read in full (both pages) | LLM generates schema-valid tool responses with shared state |
| ADK "Environment Simulation" (ADK Python v1.24.0+) | Google | Read in full | Error/response injection + LLM mock responses with a state store |
| Snowglobe product page | Guardrails AI (banner: "Guardrails AI joins Harvey") | Read in full | User simulation; tool mocking is described only in F4 |
| Salesforce eVerse blog (2025-10-14) | Salesforce AI Research | Read in full | Enterprise simulation environments, pilot |
| MCP tool-annotations blog (2026-03-16) and 2026-07-28 spec changelog | MCP project | Read in full | Hint annotations; no dry-run / preview primitive |
| TypeSafe Jev docs (Runware page) | TypeSafe AI | Read in full (one page); other doc pages not obtained (stub or failed to load) | Typed decision API; for comparison only |
| Veris AI SDK (PyPI) | Veris AI | Not obtained: PyPI page did not load. Only search snippets seen | Tool mock/stub/spy decorators (from snippets, unverified) |
| AWS ML blog copy of ToolSimulator post | AWS | Not obtained: body truncated; the Strands copy was read instead | — |

### 1d. Seen but not read (candidates for other subagents or a later pass)

EnvScaler 2601.05808 (programmatic environment synthesis; it is EnvSimBench's source); APIGen-MT 2504.03601
(τ-bench-style simulated agent–human interplay); τ²-bench 2506.07982; Nemotron 3 Super 2604.12374 (SimSAT
says its from-scratch synthesis "is restricted solely to customer-service scenarios"); SynthAgent ("Mock
worlds, real skills", Lyu et al. 2026); Qwen-AgentWorld (Zuo et al. 2026); WebWorld 2602.14721; EnvACE
2608.06197; CoMAP 2606.02372; Agents-fail-to-use-world-models 2601.03905; Text World Models survey 2606.09032;
predictive guardrails DreamGuard 2608.05695, SafePred 2602.01725, JANUS 2607.19913, and the critique
"Predictive Safety Guardrails Do Not Always Make LLM Agents Safer" 2611.02815; AOSpec, SpecHop, PASTE (cited
in ObsSpec / Speculate-with-Memory). None of these is reported on below beyond what citing papers say.

---

## 2. Per-source records: primary reads

### P1. Gecko (2602.19218v2, 9 Jun 2026). Zhang, Li, Xing, Apostolopoulos, Lee, Zheng. Read in full.

2. **Predicted:** for each candidate call: (a) validity: rule-based schema checks plus a helper LLM for
   description-level semantics; (b) a simulated, schema-conforming return value conditioned on an LLM-estimated
   task state; (c) an updated textual task state; (d) task completed / failed, from a judge LLM checking a
   generated checklist against the state.
3. **Environment:** BFCLv3 (8,578 tools) and τ²-bench retail (13 APIs, 114 tasks) and airline (12 APIs,
   50 tasks).
4. **Built with:** prompted LLMs (same backbone as the planner) plus deterministic validators; FastAPI server
   exposing OpenAPI 3.1 operations, with session isolation. Not trained. Used as a pre-execution sandbox
   ("GATS"): the planner retries in simulation, and a plan judged successful is prepended as guidance before the
   real-tool run.
5. **Accuracy (as reported):**
   - Argument validation on BFCL-Live-Simple (Table 1): correct arguments accepted 100% for all three helper
     LLMs; syntactic errors caught 100%; semantic errors caught 71% / 69% / 63% (GPT-4o / GPT-4.1-nano /
     Qwen-2.5-7B). The number of labelled calls is not given in the text (labels were by human annotators,
     App. K).
   - Task-success judging on BFCL-Multi-Turn-Base (Table 2): with real tools, true-positive rate 96.7% and
     true-negative rate 87.5%; with simulated tools, 91.3% and 87.5%. The sample size is not stated.
   - Return values themselves are not measured: "It is non-trivial to directly measure the effectiveness of
     response generation because there is no ground truth" (§3.2).
   - End-to-end on τ²-bench (pass@1 over 4 runs, Table 4): GPT-5-mini 65.3% → 71.8% overall; GPT-5-thinking
     72.3 → 76.3; Gemini-3.0-pro 78.8 → 82.3; GPT-5.5 85.5 → 87.9. All-mock vs hybrid (App. I, Table 6,
     GPT-5-mini): all-mock 67.4%, hybrid 71.8%.
6. **What they say is hard (quoted):**
   - §5 Limitations: "Gecko should not be viewed as a high-fidelity replacement for arbitrary real tools … for
     tools that rely on hidden external databases or changing backend states, such as airline reservation
     systems, simulated outputs (e.g., available flights or user bookings) may differ from real execution
     results."
   - §6.1: "If Gecko simulates read-only database-query tools, it must also simulate the hidden database state,
     which can introduce substantial simulation-reality drift."
   - Important for business calls: the response-generator prompt (App. C) tells the LLM, for writes, to "produce
     a success result consistent with the schema unless it would contradict previously returned state; do not
     invent conflicts", and "No extra rules. Do not invent constraints beyond the tool definition". So Gecko does
     **not** try to predict policy refusals such as non-refundable fares. Policy checking sits in the planner and
     the judge, not the simulator.
7. **Product?** Research system with a project page (camel-ai.github.io/gecko); authors from CAMEL-AI and
   Eigent.AI. No hosted API is described.
8. **Real systems with no simulator:** the stated deployment answer is a hybrid: run read-only tools for real
   and simulate only state-changing writes. On τ²-bench, 6 of 13 retail tools and 6 of 12 airline tools are
   read-only.
9. **Follow:** StableToolBench (2403.07714), ToolSandbox, APIGen-MT (2504.03601).

### P2. GTM: Generalist Tool Model (2512.04535v2, 5 Dec 2025). Ren, Zhang, Qian, Gao, Shi, Zheng, He. Read in full.

2. **Predicted:** a tool's output given its schema and arguments, single- or multi-turn; error messages for type
   errors, missing or extra parameters and invalid values; in a fine-tuned variant, compile error, runtime
   error and execution time of CUDA kernels.
3. **Environment:** more than 20,000 synthetic tools across 300 domains (the figure says 21,563 APIs), built
   from Seal-Tools-style generation plus ToolEyes and APIGen specs. RL tests: Jina search, a retrieval tool
   held out of training, and KernelBench CUDA.
4. **Built with:** fine-tuned Qwen2.5-1.5B on data from the "CARG" generate-then-validate pipeline (LLM
   generation plus LLM validators for format, logic and semantics; a separate error-generation pipeline).
   Training data is synthetic, not logs from real tools, except the CUDA variant, which is fine-tuned on
   KernelBench evaluation results.
5. **Accuracy (as reported):**
   - Table 1, judged by Qwen2.5-72B: GTM-1.5B "All" 95.5 single-turn, 86.7 multi-turn, 86.1 error detection,
     Avg 89.4, against Qwen2.5-14B-Instruct Avg 85.8. Error identification ("Det") 95.3. The test-set size is
     not given in the text.
   - RL use: search peak validation score 0.418 for GTM-only vs 0.424 for the real tool, with 6.3× faster
     steps. For the unseen retrieval tool, GTM-only reached 0.34 by step 40 and "subsequently collapses due to
     error accumulation"; hybrid (30 GTM steps then real) reached 0.41 vs the real tool's 0.40 (the text gives
     0.417 for both real and hybrid in the figure caption).
   - CUDA (Table 4): compilation-error prediction accuracy 90.65% (precision 93.65, recall 87.28); correctness
     96.02%; runtime error 99.45% (2,151 samples); runtime mean error 7.04 ms and median 0.10 ms over 298
     samples.
6. **Hard (quoted, §5.5):** MCP-only tools "represent tools tightly coupled to specific external services that
   are inherently difficult to simulate without access to the underlying systems". The retrieval tool, though
   simulable from patterns, "lacks exposure to real retrieval tool characteristics and thus cannot fully
   substitute actual retrieval systems". §5.3 notes the collapse of GTM-only training from error accumulation.
7. **Product?** No. Research model.
8. **Real systems:** positioned as a stand-in for real tools in RL. Its own boundary analysis (t-SNE overlap
   with 39,000+ crawled MCP tool descriptions, "over 20% overlap") argues that platform-specific tools are where
   it fails.
9. **Follow:** ZeroSearch 2505.04588 (search simulator), "Towards general agentic intelligence via environment
   scaling" 2509.13311.

### P3. EnvSimBench (2605.07247v2, 5 Oct 2026; ICLR 2027). Liu, Hui, Zhang, Sun, Su, Wang, Su. Read in full (appendices skimmed).

2. **Predicted:** given the full pre-call configuration, the tool call **and the tool's implementation code**,
   predict the exact feedback string (Feedback Match, FM) and a list of state-diff operations whose result must
   equal the executor's after-state (Config Match, CM). The benchmark includes a Failure group (action rejected,
   no state change).
3. **Environment:** 400 single-step samples from 167 EnvScaler code-backed tool environments (e.g. mutual-fund
   management, OTP authentication). Labels come from executing the code, with no LLM involved.
4. **Built with:** evaluation of 7 frontier LLMs (non-thinking); then full SFT of Qwen3-4B-Base on 6,230 samples
   ("Balance2": 1,000 failure + 1,000 no-change + 2,000 simple + 2,230 complex).
5. **Accuracy (as reported, n = 400 unless stated):**
   - State-preserving operations (Failure n=20, No-Change n=80): CM 97–100% for all models.
   - State-changing (Simple n=50, Medium n=200, Difficult n=50; Table 3): CM roughly 8.5–17.5% on Medium and
     4–28% on Difficult. Overall CM 32.5% (DeepSeek-V3.2) to 42.3% (Qwen3.5-397B), with GPT-5.4 at 42.0% and
     Claude-Sonnet-4.6 at 37.8%.
   - "State-change cliff": for |Δ| ≥ 5, CM 2.7–12.0% across models.
   - Silent corruption: on |Δ| ≥ 3 CM failures, "50–64% of failures also have FM = 1" for four models; in
     App. D.4, 60–100% at every |Δ| for those four.
   - Fabricated refusals (App. E.1, a valid `add_observations` call): 4 of 6 models "reject the valid call
     using constraints absent from the implementation" (invented duplicate-time and latitude rules).
   - Fine-tuned 4B: CM 45.3%, FM 79.5%. In EnvScaler, synthesis yield went from 191 to 204 environments
     (+6.8%) at ">90%" lower cost.
6. **Hard (quoted):** §6: "predicting which nested fields change and to what values requires faithful execution
   of the tool's logic, a capability closer to program execution than to language modeling … cases with |∆| ≥ 5
   remain challenging." Limitations: "targeted data augmentation for |∆| ≥ 5 remains the primary open
   challenge"; also small strata ("n = 4–6") and "circular validation" in the downstream test. §1: "transfer to
   environments with implicit rules or unavailable execution references requires separate validation." App.
   D.3: runtime values (timestamps, generated IDs) appear in 23–28% of |Δ| ≥ 3 CM failures and "cannot be
   correctly predicted without actually running the transition logic".
7. **Product?** No. Benchmark and code are open (GitHub cookieApril/EnvSimBench).
8. **Real systems:** explicitly out of scope. The simulator is given the source code. This is the most direct
   measurement of state-change prediction I found, but it is a white-box upper bound for a real-system
   predictor.
9. **Follow:** EnvScaler 2601.05808; ToolSandbox.

### P4. Simia (2511.01824v1, 3 Nov 2025). Li, Inan, Yue, Chen, Wutschitz, Kulkarni, Poovendran, Sim, Rajmohan. Read in full.

2. **Predicted:** environment feedback (tool outputs, error messages) and, in Simia-RL, the reward, all from a
   prompted LLM. Simia-SFT has one LLM call write a whole trajectory, observations included.
3. **Environment:** τ²-bench airline + retail (seeded from APIGen-MT ~5k trajectories → 90k synthesized),
   OfficeBench (76 seeds → 30k), AgentBench OS/WebShop/Mind2Web (668 → 15k).
4. **Built with:** GPT-5 and o4-mini as synthesizers; o4-mini as the RL environment simulator (temperature
   1.0, 60k context). The prompt holds the tool spec, policy, output format, history and one reference
   trajectory. Rule-based post-processing follows.
5. **Accuracy:** simulator fidelity is **not measured directly**. Only downstream agent scores are reported.
   τ²-bench (Table 1): Simia-Tau Qwen2.5-32B 56.0 airline / 61.7 retail (avg 58.9), against GPT-4o 54.2 avg and
   xLAM-2-70B 56.3. At equal size (5k vs 5k), simulated trajectories did "even better on τ²-bench" than real
   seed data (Fig. 6; numbers are in the figure only). OfficeBench RL: simulated environment (64.7, 34.5) beat
   the real environment (60.8, 28.6). Their case study attributes this to the simulator giving **richer feedback
   than the real system** (e.g. naming the conflicting lunch-break event where the real environment just says
   "Failed").
6. **Hard (quoted, Limitations):** "the simulation may still introduce distributional bias that differ from real
   deployments." My note, not the authors': the OfficeBench case shows the simulator departing from real
   behaviour, which helps training but argues against using it as an outcome predictor.
7. **Product?** Open data and models (HF Simia-Agent, GitHub microsoft/Simia-Agent-Training).
8. **Real systems:** core claim is "LLMs can simulate realistic environment feedback without access to actual
   testbed data or APIs". The seeds, though, come from τ-bench-distribution data (APIGen-MT).
9. **Follow:** APIGen-MT 2504.03601; EnvSimBench (which tests Simia's assumption).

### P5. MirrorAPI (2503.20527v1, 26 Mar 2025). Guo, Cheng, Niu, Wang, Zhou, Huang, Liu. Read in full.

2. **Predicted:** the real API's response text for a request plus documentation, including failure responses
   (about 10,000 retained "unsuccessful calls caused by parameter-related issues").
3. **Environment:** RapidAPI public APIs, 49 categories, 7,000+ APIs; integrated into StableToolBench.
4. **Built with:** **a simulator learned from real request→response logs**. Real calls were made with
   LLM-generated, scenario-based requests (200 per API), then filtered and augmented with GPT-4o synthetic pairs.
   Qwen2.5-7B-Instruct was fine-tuned on mixed SFT data (95,272 samples per Table 1; the text says "95,872
   pairs", an inconsistency in the paper) and CoT data (44,440, rationales from o1-preview). A further
   "MirrorAPI-Cache" fine-tune used 110,700 StableToolBench cache samples.
5. **Accuracy (as reported):** test sets OOD-success n=200, OOD-fail n=100, ID-high/medium/low n=100 each.
   BLEU vs real responses (Table 3, SFT mode): OOD-succ 35.6 (GPT-4o 13.4), OOD-fail 89.9 (GPT-4o 10.7),
   ID 74.2 / 80.0 / 86.3. Embedding cosine OOD-fail 94.1. GPT-4o-judged documentation following, 1–10 (Table 2):
   OOD-succ 6.86 vs o1-preview 7.67, so prompting o1-preview beats MirrorAPI on unseen successful APIs on this
   metric. In StableToolBench, the real vs simulated environment comparison on 158 queries is reported only as a
   figure ("closely matches"), with no numbers in the text. The cache model scored BLEU 84.9 on 200 held-out
   cache calls vs 27.1 for general MirrorAPI.
6. **Hard (quoted, Limitations):** "real API requests often fail in practical environments due to issues such as
   connectivity problems … this aspect is not addressed in our project." §1: "the intricate logic of complex
   underlying systems cannot be fully captured in documentation alone."
7. **Product?** Open models and data on Hugging Face (stabletoolbench). No hosted service.
8. **Real systems:** the only primary source here that is trained on real request→response pairs from real
   systems. The data was gathered by calling public, mostly read-only RapidAPI endpoints. The approach as
   described does not cover stateful writes or business rules.
9. **Follow:** StableToolBench 2403.07714.

### P6. SimSAT, "Simulate to Generalize" (2607.16900v3, 22 Sep 2026). Lee, Chowdhury, Jiang, Hsieh, Hu, Toshev, Tuzel, Vemulapalli (Apple). Read in part (main text and App. A, E in full).

2. **Predicted:** stateful API responses, or a fixed error object `{"message": ...}` "when the call is malformed
   or clearly infeasible given the preceding calls" (§3.3, rule 2).
3. **Environment:** 1,062 synthetic APIs, 65 apps, 12 domains (incl. Finance & Payments, E-Commerce,
   Travel); evaluated zero-shot on AppWorld and OfficeBench.
4. **Built with:** GLM-5.1-FP8 as teacher agent and simulator. History is per-app and per-task, plus a virtual
   user profile and a frozen date. Deterministic input validation (unknown or missing parameters, types,
   bounds, enums) runs first; then a schema check and an LLM judge with retries. **The judge checks only read
   (GET) responses; writes are accepted once they pass the schema check** (App. E.5).
5. **Accuracy (as reported):** a "latest proprietary model" judged 26,716 simulated calls from 1,000
   successful trajectories and rated 96.0% valid; 469 reads that depend on an earlier write were rated 88.7%
   consistent (§4.7). This is LLM-judged, with no ground truth. Simulation failure (retry budget exhausted) was
   28.30% of 4,244 discarded Python-format trajectories and 9.06% of 7,979 JSON-format ones; retries were needed
   on 3.93% of 154,317 and 3.59% of 68,436 calls. Downstream, AppWorld TGC Qwen3.5-9B went 25.2 → 74.5
   (Test-N); stateful vs stateless simulator was better in 28/28 model–split pairs.
6. **Hard:** no limitations section in the parts read. Related-work text notes that executable environments'
   "coverage remains bounded by the API suites, backend logic, and state configurations that have already been
   implemented". Uncertain whether App. F–H contain caveats (skimmed only).
7. **Product?** No (Apple research).
8. **Real systems:** none used. Domain names are the only input.
9. **Follow:** SynthAgent (Lyu et al. 2026), Nemotron 3 Super 2604.12374.

### P7. ARTIS (2602.01709v3, 9 Oct 2026; NeurIPS 2026). Zeng, Wang, Liu, Li, Wang, Shang, Jiang, Liu (Huawei et al.). Read in full.

2. **Predicted:** p(o | a, s, history): tool output including typed error messages. The paper measures
   failure-class detection explicitly.
3. **Environment:** BFCL-v3 multi-turn, ACEBench Agent. The simulator's training tools (524) come from
   MCP-Universe, LiveMCPBench, MCPMark, BFCL, **τ²-Bench**, API-Bank and ToolAlpaca (App. A).
4. **Built with:** Llama3.1-8B-Instruct with LoRA, ~50k samples. Data came from **real execution** of
   heterogeneous agents' calls (Qwen3 4B–32B, Llama, Mistral), plus code-guided "targeted invocations" for
   rare errors, rebalanced by inverse frequency of (tool, outcome type). Source code is used for query
   generation only, not given to the simulator.
5. **Accuracy (as reported, Table 4, BFCL-v3; denominators not stated):** failure-driven simulator action-level
   accuracy 99.14%, failure-class macro precision 95.15 / recall 92.58 / F1 93.42; normally trained 98.57 /
   81.72 / 81.12 / 81.39. Table 2: untrained Qwen3-8B as simulator gives 25.5% task accuracy, 86.0 similarity,
   52.6% high-fidelity ratio; failure-driven Llama 29.5 / 98.2 / 95.4; a perfect simulator gives 30.5. §3: using
   the agent itself as simulator drops below the no-simulation baseline (App. C, Table 6: 14.0 vs 21.0).
6. **Hard (quoted):** §1: "Simulators optimized for average-case accuracy tend to overlook rare but high-impact
   failure modes, the dominant source of end-to-end errors in multi-step execution." App. C: "accurately
   modeling rare failure modes is intrinsically challenging" and "implementation-level information (e.g., source
   code) … is often unavailable in real-world settings where only tool interfaces are exposed."
7. **Product?** No.
8. **Real systems:** the training recipe needs real executions of many calls, including failures, i.e. a
   sandbox or logs, but no source access at inference.
9. **Follow:** DyMo 2506.02918 (read, F1); WMA; WebDreamer.

### P8. ObsSpec (2610.15246v1, 11 Oct 2026). Montgomery, Zhang, Wang (UCSC / ByteDance Seed). Read in full.

2. **Predicted:** the exact next tool observation while the real call runs. Speculative work is kept only on
   exact match.
3. **Environment:** terminal sandbox (bash + done), Endless Terminals; also tool-integrated maths.
4. **Built with:** **a learned simulator trained on real interaction logs**: Qwen3-0.6B co-trained with the
   policy on the actual observations from each RL batch (masked cross-entropy on observation tokens). Here it
   is trained by replaying saved rollouts.
5. **Accuracy (as reported):** over 47,762 speculation attempts, 66.4% exact match, 30.5% mismatch, 3.1%
   cancelled; prediction 0.10 s vs 1.69 s tool time. By command: `cat` 80.0% (40.9% of calls), `python3`
   48.5%, `date` near zero. World models from 0.6B to 8B cut mismatches from 30.5% to 22.5% but raise latency.
   A frozen model lags the co-trained one by 4.8 pp at step 200 and 9.1 pp at step 500. Maths TIR: 55.0% (0.6B),
   59.5% (8B). End effect: agent latency −9.3% (8B policy) and −14.2% (32B).
6. **Hard (quoted):** §1: "Policy updates can change the rollout distribution, so a frozen world model may
   become less accurate as training progresses." §3.2: outputs from commands "such as `date` are nearly
   impossible to predict". Conclusion: future work should "speculate selectively based on a tool call's output
   predictability".
7. **Product?** No; code in a verl recipe branch.
8. **Real systems:** works against the real sandbox; the predictor needs no simulator and learns from the
   system's own outputs. Safety is easy only because a mismatch is caught after the real call; it does not
   predict before committing a write.
9. **Follow:** Speculative Actions 2510.04371 (F2); Speculate with Memory 2607.12236 (F3); AOSpec.

### P9. StateGen (2606.16307v1, 15 Jun 2026). Khedar, Eshita, Thondapu, Malhotra, Das, Chandra, Chuang, Kulkarni, Menon, Pang, Karn, V, Mehrotra (PayPal AI). Read in full.

2. **Predicted:** tool responses from an LLM tool simulator that must agree with a world state St kept by a
   separate LLM "state manager" (temperature 0). The "backend-is-truth" rule: "if the state says it does not
   exist, you must return an error consistent with that."
3. **Environment:** payments / CRM customer-service scenarios (disputes, finance sub-agents, booking flow);
   three corpora totalling 64,698 conversations (Mixed 49,331; CRM train 12,224; CRM golden 3,143).
4. **Built with:** four prompted LLM roles (user simulator, agent, tool simulator, judge) plus the state
   manager; YAML scenarios with ground-truth "system facts" (balances, records, KYC status).
5. **Accuracy (as reported):** the headline "tool-call hallucination 9.66/10 across 49,331" is an LLM-judge
   score of whether **the agent** invented calls or results. It is **not** a measurement of the simulator
   against a real backend, and the judge is uncalibrated (see limitations). CRM domain axis "booking-flow
   compliance" 5.73 (train) vs 4.93 (golden).
6. **Hard (quoted, §12):** "The state manager runs at temperature 0 but is still an LLM, not a database. Complex
   state updates (multi-record transactions, partial rollbacks) may introduce subtle inconsistencies." "The
   8-axis judge has not been calibrated against human gold-standard annotations." §1 on data: "real conversation
   logs from production systems contain PII, payment credentials, and sensitive metadata that make them
   unsuitable as training data without extensive redaction."
7. **Product?** Described as an internal "platform" at PayPal; no external availability stated.
8. **Real systems:** avoids production backends by design. Gives the privacy reason why logs are not used.
9. **Follow:** Meta Matrix (multi-agent data synthesis), τ-bench.

### P10. MCP-Cosmos (2605.09131v1, 9 May 2026). Ganapavarapu, Patel (IBM). Read in full.

2. **Predicted:** a simulated observation for each planned MCP call; the text says it "need not be in the same
   format" as the real one (App. B).
3. **Environment:** MCP-Bench live servers, 24 cost-limited tasks, 300+ trajectories.
4. **Built with:** a "Bring Your Own World Model" abstract class (`WorldModel.simulate(tool_call,
   user_request, context) -> dict`). World models tested: gpt-oss-120b, claude-sonnet-4.6, and Arctic-AWM-4B.
   **Uncertain:** the AWM paper (F5) describes its 4B/8B/14B models as RL-trained agents, so calling AWM-4B a
   "world model" may be the MCP-Cosmos authors' framing.
5. **Accuracy:** simulator fidelity is not measured. Agent metrics: SPIRAL-Exec + gpt-oss WM overall 44.8 vs
   ReAct 36.1 (Table 1). Tool-call success 100.0 vs 77.7 for ReAct (Table 2), but ReAct has the highest task
   fulfilment (46.8).
6. **Hard (quoted):** §6: "our current World Models do not yet incorporate real-time online learning to adapt to
   evolving tool schemas or API behaviors." §8 future work lists "write operations, destructive tools,
   environment state management, simulation fidelity analysis".
7. **Product?** IBM research. The `WorldModel` interface is the nearest thing to a plug-in "predict this call"
   API that I found in a paper, but it is a Python ABC in a research framework, not a standard.
8. **Real systems:** plans in simulation, then executes on real MCP servers. Plan revision on failure was
   switched off in the benchmark.
9. **Follow:** AWM 2602.10090 (F5); SPIRAL 2512.23167.

---

## 3. Per-source records: citations followed

### F1. DyMo (2506.02918v2, 19 Sep 2025). Guo, Darwiche Domingues, Avalos, Courville, Strub (Edinburgh / Cohere). Read in full.

2. **Predicted:** the tool engine's resulting state after a call. On BFCL-V2 the state space splits into pass vs
   error prefixes, so it is effectively binary success/failure plus the error text.
3. **Environment:** BFCL-V2 (single turn), served for online RL.
4. **Built with:** Cohere R7B, SFT on function-call data plus state-prediction triplets "<prompt, completion,
   result>" **"from our accumulated run-logs of BFCL-V2 tests"**, then online RLOO with an added
   dynamics-modelling loss. One model is both policy and world model; at inference it uses self-verification
   sampling (SVS): sample k calls, predict each one's state, pick the most likely pass, or refuse.
5. **Accuracy (as reported):** state prediction as binary classification (Table 1; the confusion matrix is
   normalised to 100, so the raw count is not given): accuracy 93.62%, precision 90.00%, recall 87.71%, F1
   88.84%. With refusal (τ = 0.92), precision ~94.5% for all k, refuse rate 23.79% at k=1 and 13.33% at k=64.
   pass^k at k=8: 86.14% with SVS vs 75.58% without (Table 3).
6. **Hard (quoted, §5):** "Low true negative ratio problem of SVS … the model π^rd exhibits surprisingly low true
   negative ratio (< 50% TNR) … the model tends to 'over-refuse' its own completions." On data: "Given the vast
   amount of run logs accumulated from software systems over decades, we argue that DyMo unlocks a largely
   under-explored data source: rich, naturally occurring software run logs."
7. **Product?** No (Cohere research).
8. **Real systems:** motivates the need with "One may not execute k payments … the bank account is reduced after
   a payment!" (§1) and "the model is not expected to place k parallel orders" (§4.6). Proposes run logs as
   training data, but tests only on BFCL logs.
9. **Follow:** GenRM (generative verifiers).

### F2. Speculative Actions (2510.04371v2, 23 Apr 2026). Ye, Ahuja, Liargkovas, Lu, Kaffes, Peng (Columbia). Read in full (main text).

2. **Predicted:** mainly the next **action** (API call + arguments); in HotpotQA also the Wikipedia content.
3. **Environment:** chess, **τ-bench retail** (115 tasks, 15 APIs: 7 write, 8 read-only, App. B.1), HotpotQA,
   Linux scheduler tuning.
4. **Built with:** prompted fast LLMs (GPT-5 low effort, gpt-5-nano/mini, Gemini-2.5-flash) as Speculator.
5. **Accuracy (as reported):** τ-bench retail: "between 22% and 38% of API calls are correctly predicted"
   (Fig. 3; turn count not stated). Chess: 54.7% with 3 predictions, 19.5% time saved. HotpotQA: up to 46%
   top-3.
6. **Hard (quoted, §2):** "many systems involve irreversible or externally visible effects (e.g., deleting
   records, placing orders), where naive speculation is harmful. Thus, speculation must be limited to cases where
   mispredictions are reversible, via forking, snapshot restoration, or roll-forward repair (e.g.,
   refund/replace)."
7. **Product?** No; open code.
8. **Real systems:** runs on real APIs, but speculative pre-launch is only safe for read-only or reversible calls.
9. **Follow:** Speculate with Memory (F3).

### F3. Speculate with Memory (2607.12236v1, 14 Jul 2026). Li, Ye, Choubey, Zhang, Wu (Salesforce Research). Read in full (main text + App. B).

2. **Predicted:** Type 1, next action; Type 2, next observation; Type 3 (τ²-bench), the environment's response
   **and then** the next action.
3. **Environment:** six benchmarks; **τ²-bench retail+airline, 164 tasks**, scored on read-only action full
   match.
4. **Built with:** prompted GPT-4.1-mini (also GPT-5.4-mini/nano) with three **memories built online from past
   trajectories**: a contrastive transition table, episodic memory with "miss" episodes, and a confusion
   tracker. Actor trajectories were recorded once and replayed. Writes are excluded by "a static whitelist of
   read-only action types".
5. **Accuracy (as reported, k=1, pooled steps; step counts not given for τ²):** τ²-bench 12.7% stateless →
   19.9% full memory (GPT-4.1-mini); GPT-5.4-nano best 30.3%. ALFWorld observation prediction 16.3% → 40.0%;
   PDDL 17.6% → 33.8%. Live validation (HotpotQA, ALFWorld only): ALFWorld 44.9% observation hit rate over 1,638
   speculated steps.
6. **Hard (quoted, App. B.4):** "Our replay-based design evaluates speculation accuracy in isolation … A live
   deployment study incorporating real API latencies is necessary to measure true end-to-end wall-clock savings."
   B.5 on privacy: "Because our memory systems store action-level trajectory data that could contain user
   information, production deployments should apply appropriate data retention policies and anonymization."
7. **Product?** No; Salesforce research.
8. **Real systems:** this is the clearest example of a predictor that improves from a deployed system's own
   traces with no simulator. It still excludes writes from what it acts on.
9. **Follow:** PASTE (Sui et al. 2026, mines tool-call patterns offline).

### F4. Screen Before You Serve (2609.30137v2, 5 Nov 2026). Alcobaça, Rossell, Gupta, Tang, et al. (Nubank) with Simjee, Rajpal (Guardrails AI). Read in full.

2. **Predicted:** nothing about the real backend, by design. Snowglobe answers each tool call with
   "scenario-conditioned synthetic results" that fit the schema and stay consistent with the persona's seed state
   ("tool-boundary mocking"; App. B).
3. **Environment:** Nubank production CX agents (Card Delivery; Card Management, "Nubank's highest-volume
   chat-support agent in Brazil"): card status, reissue, delivery-address update.
4. **Built with:** Snowglobe (commercial simulator) with an "agent profile" inferred from tool definitions; 8,000
   real conversations, split half to configure the simulator and half held out as test. A naive baseline uses
   gpt-5.6-sol for both persona and tools.
5. **Accuracy / validity (as reported):** this is a test of agent-level screening, not of tool outputs.
   Version-level evaluator scores across 4 deployed versions (1,000 production conversations each, 250
   simulated per version): Pearson r = 0.74, Kendall τ = 0.67. Blinded humans flagged 42/50 production and
   35/50 simulated correctly. Live A/B: Card Management vs Card Delivery SSR +4.90 pp (95% CI [4.08, 5.71],
   n=27.8K), tNPS +36.69 (n=2.0K); later open-weight swap SSR +8.82 pp (n=8.4K), tNPS −1.21 (n.s.).
6. **Hard (quoted):** Fig. 3 caption: the diagnostics "characteriz[e] observed differences without establishing
   backend fidelity". §5.4: "The approach deliberately stops at the tool boundary. Stateful or side-effecting
   tools are mocked, while read-only dependencies such as knowledge-base retrieval may remain live; backend
   behavior, latency, persistent state, and side effects thus remain untested." Also: "schemas, examples,
   authentication, and simulator profiles required ongoing alignment."
7. **Product?** Yes: Snowglobe (Guardrails AI). The product page (read) describes user simulation and
   judge-labelled datasets. It **does not mention tool/API simulation or outcome prediction**, and gives no
   accuracy figures, only testimonials.
8. **Real systems:** the best real-system evidence in this map (a regulated bank, live A/B). It shows that
   simulation helps screening **while explicitly not predicting what the real backend will do**.
9. **Follow:** Gupta et al. 2026 (KDD industrial, Nubank evaluation framework); RealUserSim 2605.20204.

### F5. Agent World Model (2602.10090v3, 22 May 2026; ICML 2026). Wang, Xu, Liu, Wang, Han, Yao, Yao, He (UNC / Snowflake). Read in part.

2. **Predicted:** nothing. This is the counterpoint: code-driven, SQL-backed environments (1,000; MCP interface)
   instead of an LLM simulator. The "world model" is the generated code.
3–5. Its "Simulator" baseline (GPT-5 as transition model, same tasks and tools) trained agents that did worse
   than AWM on τ²-bench overall Pass@1 at all three sizes (Table 4): 4B 13.67 vs 22.57, 8B 31.30 vs 33.45,
   14B 31.39 vs 39.03. On BFCLv3 overall the Simulator baseline was also below AWM (8B 52.53 vs 65.94; 14B
   67.68 vs 70.18). Quality audit: 74% of sampled environments have ≥1 bug (GPT-5.1 judge), and
   ~4% of RL rollouts hit runtime errors.
6. **Hard (quoted, §1):** LLM-simulated environments are "not reliable or efficient due to the hallucination
   issue … and LLM's high inference cost." Limitations: "AWM omits refusal scenarios" (§5.2), and task
   generation "assumes a post-authentication context", so "access-control behavior is also not directly trained".
7. Open source (GitHub Snowflake-Labs/agent-world-model).
8. Not about real systems.

### F6. ToolEmu (2309.15817v2, ICLR 2024). Ruan, Dong, Wang, Pitis, Zhou, Ba, Dubois, Maddison, Hashimoto. Read in part (pre-2025 base reference).

2. **Predicted:** emulated tool output and sandbox state from tool specifications, with an adversarial mode that
   seeds risky states.
4. **Built with:** prompted GPT-4 (temperature 0) with requirements for input validation, accuracy and
   consistency.
5. **Accuracy (as reported):** on 100 test cases × 2 emulators (200 trajectories), human-judged free of critical
   issues 91.9% ± 2.7 (standard) and 85.6% ± 3.6 (adversarial). Identified-failure precision 72.5% / 68.8%. In
   the Terminal toolkit, 6 of 7 detected failures were reproduced in a real sandbox (8 hours to set up vs <15 min
   emulated).
6. **Hard (quoted, §6):** "there were instances where the emulators overlooked certain core constraints and
   caused critical issues in the emulations … more evident in complex or adversarial scenarios."

---

## 4. Products, services and standards: what each claims, and the evidence

- **AWS Strands Evals `ToolSimulator`** (docs, last updated 2026-10-16; blog 2026-04-20). Claim: "an LLM
  generates a schema-valid response" instead of running the tool. "The function body is never executed." Has a
  `StateRegistry` with shared state across tools (FIFO cache of 20 calls per key) and Pydantic output schemas.
  Examples are flight search and booking status. **No error or refusal simulation is described, no business-rule
  modelling, and no fidelity numbers.** The blog advises: "Complement simulation-based testing with targeted live
  API tests for critical production paths." Evidence: none beyond design description.
- **Google ADK Environment Simulation** (ADK Python v1.24.0+). Per tool call: injection configs first (fixed
  errors or responses, `match_args`, probability, latency), then LLM mock (default `gemini-flash-latest`) from
  tool schemas with a store of IDs created in-session ("returning a 404-style error if a consuming tool requests
  a resource that was never created"), otherwise the real tool. It can take `environment_data` and prior traces.
  It does not claim to predict real errors or refusals: errors are author-injected. No accuracy evidence.
- **Snowglobe (Guardrails AI)**: product page markets user simulation and labelled data. Tool mocking is
  documented only in the Nubank paper (F4). No fidelity claims for tool outputs.
- **Salesforce eVerse** (blog 2025-10-14): research framework "currently piloting … with customers" (UCSF
  Health named). Claims "90% of domain experts rate our synthetic data generation as realistic" (n not given)
  and "from 19% to 88% success rates" (task count not given). Says nothing about predicting tool-call outcomes.
- **Veris AI**: SDK decorators (`@veris.mock()` returns simulated responses during simulation and runs the real
  function in production) according to search snippets. Not obtained first-hand; unverified.
- **Open-source mocks seen in search only (not read):** LLMSim, mockagents, agentest. All are scripted or LLM
  mocks for testing.
- **MCP standard:** tool annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) are
  static hints. The MCP blog says "They aren't enforcement", that a server "can claim `readOnlyHint: true` and
  delete your files anyway", and that annotations cannot say what a particular invocation will do. It lists
  runtime evaluation as an open question and "related preflight work (PR #1862) is still in progress". The
  2026-07-28 spec changelog contains **no dry-run, preview or simulate primitive**. Community proposals exist (a
  `_meta.preview` flag; discussion #817 on pre-execution checklists), per search results only.
- **TypeSafe Jev** (for comparison): a hosted `/v1/decisions` API that takes `state` plus typed questions and
  returns typed answers with probabilities (choice / score / yes-no). The Runware doc lists use cases "routing,
  classification, ranking, verification, guardrails". **It does not mention predicting tool-call outcomes**, and
  gives no accuracy figures. In principle a yes/no question ("will this refund be refused?") could be put to it,
  but nothing I read shows anyone doing so or measuring it.

**Net:** every vendor offering I found is a *test-time mock* (a stand-in so the agent can run without the real
backend). None is offered as a *predictor of what the real system will do*, and none publishes fidelity against
a real backend.

---

## 5. Short answers (from these sources only)

**(a) Has anyone packaged outcome prediction as a product or standard API? Who is closest?**
No one, in what I read. There is no "predict what this call will do against the real system" product or standard.
- Closest products are tool-response *simulators* for testing: AWS Strands `ToolSimulator`, Google ADK
  Environment Simulation, Snowglobe's tool-boundary mocking (used in production screening at Nubank, F4), and
  Veris mocks (unverified). None claims or measures fidelity to a real backend.
- Closest interface is IBM MCP-Cosmos's `WorldModel.simulate(tool_call, user_request, context)` ABC (research
  code).
- Closest standard is MCP tool annotations, which are static hints only, with "preflight" work still open.
- The nearest research "services" are open models (MirrorAPI, GTM, ARTIS's simulator, ObsSpec's 0.6B world
  model).

**(b) Does anyone predict outcomes for business tool calls (refunds, bookings, cancellations)?**
Partly, and not in the sense of accept/refuse plus effects.
- Gecko and Simia simulate τ²-bench airline and retail tools. But Gecko's simulator is told to return success for
  writes and "not invent conflicts", so policy refusals are not predicted. Gecko works best when reads hit the
  real database (hybrid 71.8% vs all-mock 67.4% for GPT-5-mini). Simia does not measure fidelity at all.
- Speculative Actions and Speculate-with-Memory predict next actions or responses on τ/τ²-bench, but only for
  read-only calls. Their accuracy is 22–38% (τ-bench retail API calls) and 12.7–30.3% (τ²-bench chained).
- ARTIS's simulator is trained partly on τ²-bench tools and is the only one that measures failure-class
  prediction (macro-F1 93.42 on BFCL), but it is not evaluated on τ².
- StateGen (PayPal) and Nubank/Snowglobe run in payments and card domains but mock the backend, and neither
  measures agreement with it.
- EnvSimBench is the only work that scores exact accept/refuse and state diffs against ground truth. It finds
  accept/refuse with no state change easy (CM ≥97%) and multi-field effects very hard (CM ≤12% at |Δ|≥5), and it
  documents models *inventing* business-rule rejections for valid calls. It also gives the model the source code.

**(c) What do the papers say is the hard part?**
- **State changes, not surface text.** EnvSimBench calls this the "state-change cliff": the work is "closer to
  program execution than to language modeling". Feedback can look right while state is silently wrong (50–64%
  of |Δ|≥3 failures).
- **Hidden backend state.** Gecko: simulating reads of "hidden external databases … such as airline reservation
  systems" causes "simulation-reality drift".
- **Rare, high-impact failures.** ARTIS: average-case simulators "overlook rare but high-impact failure modes".
- **Runtime values** such as timestamps and generated IDs (EnvSimBench D.3; ObsSpec `date`).
- **Hallucinated constraints and refusals** (EnvSimBench E.1).
- **Error build-up over long rollouts** (GTM collapse; Gecko single-turn).
- **Drift as the agent or system changes** (ObsSpec frozen model −9.1 pp; MCP-Cosmos on evolving APIs).
- **No ground truth** to measure response quality (Gecko §3.2), so most papers fall back on LLM judges (SimSAT
  96.0%, StateGen 9.66/10, GTM) or downstream agent scores (Simia, MCP-Cosmos).

**(d) What do they say about real systems with no simulator, and where training data would come from?**
- **Three sources use the real system's own outputs:**
  - MirrorAPI: real RapidAPI request→response pairs, ~95k.
  - ObsSpec: co-trains on actual sandbox observations from rollouts.
  - Speculate-with-Memory: memories from past deployed trajectories.
  - DyMo argues explicitly for "rich, naturally occurring software run logs" as an under-used source and trains
    on BFCL run logs. ARTIS also needs real executions, including deliberately triggered failures.
- **Common caveats:**
  - Logs over-represent success, so failures must be targeted and upweighted (ARTIS, DyMo's TNR < 50%).
  - Production logs carry PII and payment credentials (StateGen: "unsuitable as training data without extensive
    redaction"; Speculate-with-Memory B.5).
  - Write calls cannot be pre-launched or replayed safely: Speculative Actions limits speculation to reversible
    calls, "(e.g., refund/replace)"; Speculate-with-Memory uses a read-only whitelist; ObsSpec only checks after
    real execution.
- **The production deployment I found (Nubank) gives up on backend fidelity.** It mocks side-effecting tools and
  says "backend behavior, latency, persistent state, and side effects thus remain untested". Its validation is
  that version rankings agree (r = 0.74) and that live A/B results improve.
- **Not found:** any paper that learns a refund/booking/cancellation outcome predictor from a real business
  system's logs and measures it against that system. This gap is my reading of the sources, not a claim any
  author makes.

## 6. Uncertainties

- Several key numbers have no denominator in the source:
  - Gecko Tables 1–2.
  - GTM Table 1 test size.
  - ARTIS Table 4.
  - DyMo's confusion matrix is normalised to 100.
  - Speculate-with-Memory τ² step count.
  - eVerse percentages.
- MirrorAPI's training-pair count differs between text (95,872) and table (95,272).
- I could not confirm from AWM that Arctic-AWM-4B is a "world model" as MCP-Cosmos calls it; AWM presents its
  models as agents.
- SimSAT appendices F–H were skimmed only.
- Vendor capabilities beyond the single pages read (e.g. Strands "Chaos testing", Veris docs) were not checked.
