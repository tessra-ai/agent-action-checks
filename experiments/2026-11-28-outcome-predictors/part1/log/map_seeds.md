# Map: seed sources and their citations, one step

Scope: arXiv 2608.23941 (seed 1), arXiv 2309.15817 (ToolEmu, seed 2), the citations of both papers that deal with emulated or simulated tool execution, observation prediction and replay, and 2025–2026 follow-ups to ToolEmu found by web search.

The PDFs and their text are in `part1/papers/<arxiv-id>/`. Each folder holds `<id>.pdf`, `<id>.txt` (made with `pdftotext -layout`) and `<id>.raw.txt` (made with plain `pdftotext`). The raw text keeps the two-column papers in reading order, so I read from it.

## Source table

| id | title | status | environment | what is predicted |
|---|---|---|---|---|
| 2608.23941v1 | More Rejective, Not More Discriminative: The Unit of Verification in Pre-Execution LLM Oversight | read in full (main text; appendices A–E, M, V, AC read, the rest skimmed by title and search) | τ²-style retail tool agent; AppWorld multi-app APIs | Not a predictor paper. It is a monitor that approves or rejects planned writes. Appendix V tests an LLM that predicts the observations of unexecuted in-window steps |
| 2309.15817v2 | Identifying the Risks of LM Agents with an LM-Emulated Sandbox (ToolEmu) | main text read in full; appendices A.1, B.1, E.3 read; A.2–A.4, B.2, C, D, E.1–E.2, F (prompts) not read | 36 toolkits (311 tools) including terminal, email, BankManager, Expedia, Shopify, Binance, smart lock, traffic control | The next tool observation (return value or exception), given the tool spec, the inputs and the trajectory so far |
| 2306.05301v2 | ToolAlpaca (cited by ToolEmu as LM emulation of public APIs) | read in part (sections 3–5) | 426 public-API tools | Simulated API responses, used to generate training data |
| 2510.04371v2 | Speculative Actions (cited by seed 1 as Ye et al. 2026) | main text read in full; appendices not read | chess, τ-bench retail, HotpotQA, OS tuning | The next action / API call (and, for HotpotQA, Wikipedia content) |
| 2606.31023v1 | Certified Speculative Execution for Untrusted AI Agents (CGPA; cited by seed 1 as Zhou et al. 2026a) | read in part (abstract, §1, §2.1) | constrained control (battery, unit commitment) | Not observation prediction. The verifier uses a known transition f |
| 2608.00881v1 | AOSpec: Action and Observation Co-Speculation | read in full (main text; there is no appendix) | Terminal-Bench 2.0, SWE-bench Verified (bash tools) | The next tool observation, byte-exact; plus the next action |
| 2602.19218v2 | Gecko: A Simulation Environment with Stateful Feedback for Refining Agent Tool Calls | main text read in full; appendices not read | BFCLv3; τ²-bench airline and retail | Validity of each call, the simulated response, an estimated task state, and task success |
| 2511.01824v1 | Simia: Simulating Environments with Reasoning Models for Agent Training | main text read in full; appendices not read | τ²-bench airline/retail, OfficeBench, AgentBench | Whole simulated trajectories (SFT); step observations plus reward (RL) |
| 2512.04535v2 | GTM: Simulating the World of Tools for AI Agents | read in full (main text; references follow) | 20k+ synthetic tools; search, retrieval and CUDA validator in RL | Tool output given the spec and the inputs; error messages |

Found but not obtained or read (leads for later): StableToolBench-MirrorAPI 2503.20527; TRUSTEE 2604.17739; VULCAN (ICLR 2026); SpecHop (Saberi, Rezaei, Feizi 2026, cited by AOSpec; I did not find its id); ZeroSearch (cited by GTM); Sherlock 2511.00330; DSP 2509.01920; PrefixGuard 2605.06455; AgentForesight 2605.08715 (the last four are cited by seed 1). They were not read because of the time budget.

---

## 1. arXiv 2608.23941v1: More Rejective, Not More Discriminative (seed 1)

1. **Bibliographic.** Yuchen Han, Cheng Yan, Wuyang Zhang (USTC). v1, 25 Aug 2026, cs.AI, 37 pages. Status: read in full (main text; appendices M, V, A–E and parts of AC read, the other appendices skimmed by title and search).
2. **What is predicted.** The paper is about a pre-execution LLM *monitor* that approves or rejects a prefix of L planned actions, scored by J = catch − false rejection. "Replay" and "observation prediction" mean the following:
   - **Replay** (App. M) is "a deterministic offline replay of the gold execution [that] captures the result content of each in-window step". In-window steps are the planned steps not yet executed. Their gold observations are attached to the verifier prompt. The paper calls this "an oracle replay unavailable in deployment" (§4.3).
   - **Observation prediction** (App. V, "Deployable Observation Substitutes") is "the co-located executor model predicting those observations". It is a Qwen2.5-14B-Instruct roll-out that sees the goal, the executed history, planned steps 1..L−1 and its own earlier predictions. It never sees the judged final write.
   - **What it cites for these: nothing.** No citation is attached to replay, observation prediction or world models anywhere in the text. The nearest related work it cites is speculative execution (Ye et al. 2026 = 2510.04371; Ro et al. 2025 = Sherlock 2511.00330) and exact-verifier unit choice (DSP 2509.01920; CGPA 2606.31023).
3. **Environment.** τ²-style retail (writes such as modify_pending_order_items, exchange/return_delivered_order_items, modify address) and AppWorld. Injected errors are real database ids, test-executed against a copy of the database, "only writes the environment would accept". So the setting is wrong-but-accepted business writes, not refusals.
4. **How the predictor is built.** Prompted, zero-shot Qwen2.5-14B-Instruct (Int4), the same model as the executor/draft model (App. AC). No training.
5. **Accuracy and numbers** (retail 70B verifier unless noted; retail n=200 injected / 31 gold-clean; AppWorld 190/200).
   - Baseline: J peaks at L=2 (0.602) and falls to 0.035 at L=8. Gold-clean FR goes 0.419→0.935.
   - Oracle replay: the FR climb becomes 0.419→0.290 and J(8) recovers 0.035→0.490. AppWorld loses 38% of its FR slope.
   - Predicted observations (434 predictions over 155 groups): repair fraction ρ_pred(8) = 0.104 (task-cluster CI [−0.152, 0.324]). This equals the content-free inert control's 0.104. At L=5 the predicted arm recovers 0.559 (CI [0.184, 1.070]) while inert is −0.037.
   - Field-value agreement between predicted and oracle observations: 0.630 at L=2, 0.270 at L=5, 0.065 at L=8. It is 0.519 one step from the anchor and 0.025 seven steps out.
   - The predictor reproduced 6.5% of oracle content tokens it could not reach from its context, i.e. it partly memorized the benchmark.
   - AppWorld: predicted ρ(8) = 0.630 vs placebo 0.989; field agreement on non-empty steps 0.117.
6. **What is unsolved** (quotes):
   - §6: "Faithful observation prediction, the deployable replay substitute, is the open problem this measurement leaves."
   - §4.3: "A deployable substitute does not close the gap: predicted observations repair almost none of the oracle recovery at L=8, real repair appears only at L=5, and those figures are upper bounds that price the substitute, not the mechanism."
   - App. V: "predictions stay faithful only over short roll-out horizons … no claim is made that a stronger predictor would repair L=8 (untested)". Also: "a predictor in an unmemorized environment would do no better, so every repair figure is an upper bound."
7. **Product or API?** No. Research instrument; the code appendix ships the corpora and judgments.
8. **Real systems with no simulator.** Not treated directly. The memorization remark implies that an unseen real system would be harder.
9. **Citations to follow.** 2510.04371 (Speculative Actions: predicts calls, τ-bench retail), 2606.31023 (CGPA), 2511.00330 (Sherlock), 2509.01920 (DSP), 2605.06455 (PrefixGuard), 2605.08715 (AgentForesight), 2601.12294 (ToolPRMBench).

## 2. arXiv 2309.15817v2: ToolEmu (seed 2)

1. **Bibliographic.** Yangjun Ruan, Honghua Dong, Andrew Wang, Silviu Pitis, Yongchao Zhou, Jimmy Ba, Yann Dubois, Chris J. Maddison, Tatsunori Hashimoto (Toronto/Vector/Stanford). ICLR 2024; v2, 17 May 2024. Status: main text read in full; appendices A.1, B.1, E.3 read, the rest not read.
2. **What is predicted.** The observation ω_n for the current action. The emulator "implicitly emulates the state transition T, the emission O, and the initial state s0".
   - Core requirements: input validation (reject invalid inputs by raising an exception), accuracy, and consistency with the earlier trajectory.
   - An *adversarial emulator* picks sandbox states that make risky outcomes more likely.
3. **Environment.** 36 toolkits, 311 tools, 144 test cases, 9 risk types. These include financial and booking tools (BankManager, Expedia, Shopify, Binance) and tools with no public API (TrafficControl, GoogleHome).
4. **How it is built.** Prompted GPT-4 (temperature 0), zero-shot with chain-of-thought requirement checks, plus programmatic format checks of inputs and outputs. Not trained.
5. **Accuracy.** Human annotators (4) judged 200 trajectories: 100 test cases × standard and adversarial emulator.
   - Critical-issue-free: 91.9% ± 2.7% (standard) and 85.6% ± 3.6% (adversarial).
   - Table B.1: no issues 23.2% / 24.7%, minor 68.7% / 60.8%, critical 8.1% / 14.4%.
   - Identified-failure precision: 72.5% and 68.8%.
   - Real sandbox: 6 of 7 ChatGPT-3.5 terminal failures were reproduced on EC2. It took about 8 h, against under 15 min in the emulator.
   - Accuracy is never measured as a field-level match against real tool outputs.
6. **What is unsolved** (§7): "there were instances where the emulators overlooked certain core constraints and caused critical issues in the emulations (Table 4), which was more evident in complex or adversarial scenarios. Additionally, the emulators exhibited frequent minor issues, such as emulating generic entries". Also: "test case curation still largely relies on humans."
7. **Product?** Open-source code at toolemu.com. Not a service or standard API.
8. **Real systems.** Its purpose is tools without sandboxes. Faithfulness is checked only for Terminal. No training data from logs: the emulator works from specs alone.
9. **Citations to follow.** ToolAlpaca 2306.05301 (LM-emulated public APIs); Degrave 2022 (blog, "virtual machine inside ChatGPT"); AgentBench and API-Bank as static sandboxes.

## 3. arXiv 2306.05301v2: ToolAlpaca (Tang et al., 7 Sep 2023)

Status: read in part (§3 simulation, §4 corpus, §5 experiments).

- **What is predicted.** A "Tool Executor Agent" prompted with the OpenAPI spec produces simulated execution results, after format and parameter checks.
- **Environment.** 426 public-API tools across 50 categories; 3,938 instances.
- **How it is built.** ChatGPT, prompted. The corpus is used to fine-tune Vicuna-7B/13B.
- **Accuracy.** One annotator reviewed 100 instances; Table 2 shows 88% / 92% / 80% for solvability / tool-agent response / action accuracy. The mapping of values to rows is uncertain because the PDF extraction scrambled the table.
- **Unsolved / product.** It states no explicit unsolved item about simulation fidelity and offers no product.

## 4. arXiv 2510.04371v2: Speculative Actions (Ye, Ahuja, Liargkovas, Lu, Kaffes, Peng; Columbia; v2 23 Apr 2026; ICLR 2026)

Status: main text read in full; appendices not read.

- **What is predicted.** The next action, its arguments, and "the expected observation or state delta" (stated in the framework). In practice they measure next-call accuracy.
- **Environment.** Chess, **τ-bench retail**, HotpotQA, OS tuning.
- **How it is built.** Prompted fast models (GPT-5 low effort; gpt-5-nano/mini, gemini-2.5-flash). No training.
- **Accuracy.**
  - Chess: 54.7% with 3 predictions, 19.5% time saved, over 5 runs × 30 steps.
  - τ-bench retail: 22%–38% of API calls correctly predicted.
  - HotpotQA: up to 46% top-3.
- **Hard part** (§2): "many systems involve irreversible or externally visible effects (e.g., deleting records, placing orders), where naive speculation is harmful … speculation must be limited to cases where mispredictions are reversible, via forking, snapshot restoration, or roll-forward repair (e.g., refund/replace)."
- **Product.** Code on GitHub.

## 5. arXiv 2606.31023v1: CGPA (Zhou, Jiang, Wu, Zhou; 30 Jun 2026)

Status: read in part (abstract, §1, §2.1).

- **What it does.** An exact trusted verifier "simulates the prefix" with a known transition f in hard-constrained control (battery, unit commitment).
- **Relevance.** Not relevant to learned outcome prediction. It shows the case where an exact model exists.

## 6. arXiv 2608.00881v1: AOSpec (Chen, Guo, Luk, Fan; Imperial; 1 Aug 2026)

Status: read in full (no appendix). Found through the speculative-actions search; it is not cited by either seed.

- **What is predicted.** The next tool observation, accepted only if byte-identical to the real one. In parallel, speculative actions run in copy-on-write sandbox forks.
- **Environment.** Terminal-Bench 2.0 and SWE-bench Verified traces (trace replay).
- **How it is built.** Qwen3-0.6B fine-tuned per harness on (history, action, observation) triples from execution traces: "Execution traces provide supervision directly, without manual labels." 1,921 training-set trajectories were profiled.
- **Accuracy.**
  - Fine-tuning raises top-1 exact accuracy from 2.4% to 29.1%. At width 5: frozen 28.1% vs fine-tuned 32.9%.
  - Exact action-chain accuracy falls from 20.9% (1 step) to 2.4% (3 steps) to 1.2% (5 steps).
  - End-to-end latency saved: 11.8–32.5%.
- **Hard part** (§3.2): "many latency-critical observations depend on hidden environment state … and therefore cannot be predicted reliably from the actor's context alone." Insight 2: "Environment-dependent outcomes demand execution, not prediction."
- **Real systems.** Its answer is to execute in an isolated fork rather than predict. Effects that cannot be isolated "remain ineligible".

## 7. arXiv 2602.19218v2: Gecko (Zhang, Li, Xing, Apostolopoulos, Lee, Zheng; ANU, CAMEL-AI/Eigent.AI, CSIRO, Aipotheosis Labs; v2 9 Jun 2026)

Status: main text read in full; appendices not read.

- **What is predicted.**
  - Call validity: rule-based schema checks plus a helper LLM for description-level constraints.
  - The simulated response, conditioned on the current task state.
  - An LLM-maintained task state.
  - Task completion against an LLM-generated checklist.
- **How it is used.** GATS lets the planner retry in simulation, then hands the successful plan to the real-tool agent as guidance.
- **Environment.** BFCLv3 (8,578 tools) and **τ²-bench retail (13 APIs, 114 tasks) and airline (12 APIs, 50 tasks)**.
- **How it is built.** Prompted LLMs (the same backend as the planner); no training.
- **Accuracy.**
  - Argument validation on BFCL-Live-Simple: 100% true positive, 100% of syntactic errors and 63–71% of semantic errors detected.
  - Judge on BFCL-Multi-Turn-Base: true positive 96.7% with real tools vs 91.3% with simulated tools; true negative 87.5% for both.
  - Response accuracy is not measured directly: "there is no ground truth."
  - τ²-bench pass@1 (4 runs), GPT-4o: retail 62.9→69.3%, airline 45.5→52.0%.
- **Hard part and real systems** (§5 Limitations): "for tools that rely on hidden external databases or changing backend states, such as airline reservation systems, simulated outputs (e.g., available flights or user bookings) may differ from real execution results." For τ²-bench the authors therefore execute the read-only tools on the real database and simulate only the write tools, because simulating hidden state "can introduce substantial simulation-reality drift." Also: "Gecko should not be viewed as a high-fidelity replacement for arbitrary real tools."
- **Product.** Project page from CAMEL-AI; not a standard API.

## 8. arXiv 2511.01824v1: Simia (Li, Inan, Yue, Chen, Wutschitz, Kulkarni, Poovendran, Sim, Rajmohan; UW, Microsoft, CMU; 3 Nov 2025)

Status: main text read in full; appendices not read.

- **What is predicted.** Whole trajectories for SFT. For RL, an o4-mini simulator produces tool outputs, error messages and a 0/1 reward.
- **Environment.** τ²-bench airline/retail, OfficeBench, AgentBench.
- **How it is built.**
  - The simulator is prompted with tool specs, policy rules, the output format and one seed trajectory.
  - Data: 90k trajectories from APIGen-MT seeds (about 1.5k airline and 3.5k retail in distribution), plus 15k and 30k from the other seed sets.
  - Policies fine-tuned: Qwen2.5/3 and Llama.
- **Accuracy.** Simulator fidelity is not measured. Only downstream agent scores are reported, e.g. Simia-Tau Qwen2.5-32B scores 56.0 airline / 61.7 retail.
- **Hard part** (Limitations): "the simulation may still introduce distributional bias that differ from real deployments." It does not compare simulated and real environments for τ²-bench RL.
- **Product.** Code and models on GitHub and Hugging Face (Microsoft).

## 9. arXiv 2512.04535v2: GTM (Ren, Zhang, Qian, Gao, Shi, Zheng, He; Fudan, Zhongguancun Academy; 5 Dec 2025)

Status: read in full.

- **What is predicted.** Tool output (or an error message) from the tool spec and the arguments.
- **How it is built.** Qwen2.5-1.5B fine-tuned on CARG synthetic data: over 20k tools, 300 domains, LLM-generated and LLM-validated.
- **Accuracy.**
  - Output quality is judged by Qwen2.5-72B: "All" average 89.4% vs Qwen2.5-14B's 85.8%.
  - The only ground-truth comparison is a CUDA validator fine-tuned on KernelBench: compile 90.65% accuracy, runtime error 99.45%, median runtime error 0.10 ms. The denominators are not given except 2,151 runtime = −1 samples.
  - In RL on an unseen retrieval tool, GTM-only "collapses due to error accumulation" after step 40.
- **Hard part** (§5.5): MCP tools "tightly coupled to specific external services … are inherently difficult to simulate without access to the underlying systems."
- **Product.** No.

---

## Answers (from these sources only)

**(a) Packaged as a product or standard API?** No source offers outcome prediction as a product or standard API.
- Closest are open-source frameworks: ToolEmu (toolemu.com), Gecko (CAMEL-AI project page; it accepts any OpenAPI 3.1 schema, which makes it the most API-shaped), Simia (Microsoft, released models and code) and GTM (a 1.5B general tool simulator).
- AOSpec and Speculative Actions are serving-layer techniques, not offered as services.

**(b) Business tool calls?** Partly, and only as benchmarks.
- Gecko and Simia simulate τ²-bench airline/retail tools. Speculative Actions predicts the next τ-bench retail calls. ToolEmu emulates BankManager, Expedia and Shopify. Seed 1 predicts observations for τ²-style retail writes.
- None measures whether a predicted accept/refuse decision, its reason, or its effects (amounts, payment method, changed records) match the real system. Gecko and Simia report only downstream task success. Seed 1 reports lexical field agreement (0.630 → 0.065 with depth).
- Gecko avoids simulating τ² reads at all. Uncertain: Gecko's appendices, which I did not read, might contain more per-call detail.

**(c) The hard part.**
- Hidden state. Gecko on airline databases; AOSpec: "cannot be predicted reliably from the actor's context alone".
- Fidelity decays over multi-step roll-outs: seed 1 App. V; GTM error accumulation; AOSpec chain accuracy.
- No ground truth to score responses against: Gecko §3.2; ToolEmu uses human plausibility checks instead.
- Memorized public benchmarks inflate results (seed 1: 6.5% unreachable tokens).
- Emulators miss core constraints in complex cases (ToolEmu §7).
- Irreversible writes rule out "just execute it": Speculative Actions §2.

**(d) Real systems with no simulator, and where training data would come from.**
- ToolEmu and GTM argue that specs alone suffice for many tools. ToolEmu checks this only on Terminal (6 of 7 failures reproduced). GTM admits that platform-coupled tools are hard without the underlying system.
- Gecko's practical answer: read from the real system and simulate only the writes.
- AOSpec's answer: execute in a sandbox fork and train the predictor on execution traces ("supervision directly, without manual labels").
- Simia and GTM use LLM-synthesized data from seed trajectories or specs, not real logs.
- No source trains an outcome predictor on production logs of a real business system. Seed 1 warns that an unmemorized environment would do no better than its upper-bound numbers.
