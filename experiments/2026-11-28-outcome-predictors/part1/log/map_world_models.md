# Map: language world models that predict an agent action's result (web, software, OS/GUI, code), 2025–2026

Scope: LLM world models that predict what happens when an agent acts in web, GUI/OS, software and code
environments. The emphasis is on what each paper says about predicting **success or failure** and **state
changes**, as opposed to rendering the next page.
Compiled 2026-11-28. PDFs and `pdftotext -layout` text are under `part1/papers/<arxiv-id>/` (`<id>.pdf`,
`<id>.txt`, and a whitespace-compacted `<id>.c.txt`).

Search route: four web searches (web-agent world models 2026; GUI world models with success/failure; code
world models that predict output; LLMs as world models of software or tool environments). I read 12
primary sources, then followed four citations one step. Two other candidates were already in `papers/`
from a sibling agent, so I did not re-read them: Simia (2511.01824) and EnvSimBench (2605.07247).

## Table of sources

| # | arXiv id (version) | Title (short) | Status | Environment | What is predicted |
|---|---|---|---|---|---|
| 1 | 2602.14721v1 | WebWorld | Read in full (appendices skimmed) | Open web (A11y/HTML); cross-env: API, code, GUI, games | Next page state (A11y/HTML/XML/MD/NL), multi-turn |
| 2 | 2602.15384v1 | World-Model-Augmented Web Agents with Action Correction (WAC) | Read in full | VisualWebArena, Online-Mind2Web (live web) | NL description of post-action state; judge scores fail/partial/success |
| 3 | 2609.02885v1 | Discriminative World Models for Web Agents | Read in full (appendix examples skimmed) | WebArena (Go-Browse branches), WebPRMBench, WebArena-Lite | Free-form next-state text, trained to tell apart outcomes of alternative actions |
| 4 | 2602.17365v1 | Computer-Using World Model (CUWM) | Read in full (A.2/A.3 skimmed) | Desktop: MS Word/Excel/PowerPoint (GUI-360) | Textual UI-change description, then next screenshot |
| 5 | 2610.14228v1 | Latent World Action Model for GUI Agents | Read in full (most of appendix skimmed) | Android (AndroidControl, AITZ, GUI-Odyssey, AndroidWorld) | Latent next-screen embedding (auxiliary); scores candidate actions |
| 6 | 2605.10347v2 | How Mobile World Model Guides GUI Agents? | Read in full (appendix partly) | Android | Delta text, full text, HTML-rendered image, diffusion image |
| 7 | 2610.37175v1 | MLE-World | Read in full (App. A read; rest skimmed) | ML-engineering code (MLE-bench Lite) | **Exception class (crash or not)**, terminal output, validation score, confidence |
| 8 | 2602.07672v2 | Debugging Code World Models | Read in full (appendices skimmed) | Python execution (CruxEval-O, HumanEval, synthetic) | Runtime state after each line, i.e. the program's output |
| 9 | 2510.11892v2 | R-WoM: Retrieval-augmented World Model for Computer-use Agents | Read in full (App. A.1, A.2, A.5, A.6 read) | OSWorld, WebArena | Next state, multi-step rollouts, rollout ranking |
| 10 | 2606.24597v1 | Qwen-AgentWorld | Read in full for Secs 1–9 and App. C; App. A, B, D skimmed | MCP tools, Search, Terminal, SWE, Android, Web, OS | Next observation (tool response, stdout, a11y tree/HTML), including error responses |
| 11 | 2609.00048v1 | GUI-CC | Read in full (appendices skimmed) | Android (GUIOdyssey offline; emulator online) | Multi-step generated screens used as an environment |
| 12 | 2601.22130v2 | World of Workflows (WoW) | Read in full (App. A skimmed) | **Enterprise ServiceNow via MCP tools** | **Database state diffs (table audits)**; inverse: which action caused them |
| F1 | 2411.06559v2 | WebDreamer ("Is Your LLM Secretly a World Model of the Internet?") | Read in full (prompts skimmed) | VWA, Online-Mind2Web, Mind2Web-Live (live web) | NL state-change description; trajectory scored complete/on-track/incorrect |
| F2 | 2410.13232v2 | WMA web agents | Read in full (appendices skimmed) | WebArena, Mind2Web | NL description of the A11y diff (UPDATED/DELETED/ADDED) |
| F3 | 2602.03419v1 | SWE-World | Read in full (App. B read; C–G skimmed) | Repository-level SWE (SWE-bench Verified) | stdout/stderr/exit code of execution commands; **test report plus binary pass/fail** |
| F4 | 2601.03905v2 | Current Agents Fail to Leverage World Model as Tool for Foresight | Read in full (appendices skimmed) | Games/embodied (FrozenLake, Sokoban, etc.) and VQA | Uses a cloned-environment simulator; measures how agents use predictions |

---

## Per-source records

### 1. WebWorld: A Large-Scale World Model for Web Agent Training — 2602.14721v1 (16 Feb 2026)
Zikai Xiao, Jianhong Tu, Chuhang Zou, Yuxin Zuo, Zhi Li, Peng Wang, Bowen Yu, Fei Huang, Junyang Lin, Zuozhu Liu. Qwen Team (Alibaba) and Zhejiang University. **Read in full** (appendices skimmed).
1. **Predicted:** the next page state, given the instruction and up to 30 turns of history. The format is A11y tree, HTML, XML or Markdown, or a natural-language description of the change. It does not predict action success. The value model used for search outputs SUCCESS/FAILURE/ONGOING for the task, not for the action.
2. **Environment:** the open web. A cross-environment adaptation study covers API services, code, GUI and games.
3. **Build:** Qwen3 8B/14B/32B, fully fine-tuned on 1.06M trajectories, then 1K chain-of-thought samples. The trajectories come from three sources: 293K random-crawl trajectories on URLs from FineWeb and CCI 3.0; 38K from LLM agents exploring autonomously; and 94K successful task-oriented runs from Mind2Web-seeded tasks. The filtering step "prune[s] transitions where an action results in no observable state change (e.g., due to network latency or page loading failures)" (Sec 3.3).
4. **Accuracy:** on WebWorld-Bench, a GPT-4o judge gives a Factuality score (does the predicted state reflect the action's functional effect) and a pairwise "Web Turing" score. Average Factuality is 71.0 for WebWorld-32B, 71.3 for Claude-Opus-4.1, 70.3 for Gemini-3-Pro and 11.1 for WMA-8B (Table 3). Downstream, Qwen3-8B fine-tuned on 8,000 synthesized trajectories goes from 9.8 to 20.7 on WebArena and from 49.4 to 59.3 on MiniWob++. In MiniWob lookahead search (best of 3, pairwise value model), greedy scores 64.3, GPT-5 as world model 64.5, and WebWorld 65.5 with a GPT-4o value model or 67.5 with a GPT-5 value model. Cross-environment Total score on API Services at 1,500 samples: 0.299 vs 0.088 for base Qwen3 (Table 8).
5. **What the authors say is hard:** "It exhibits sycophancy by generating overly optimistic outcomes that cater to the agent's action" (Sec 7). "simulated outcomes can be overly optimistic or cater to agent expectations, potentially hindering robust policy learning" (Impact Statement). On search they say: "the bounded gains from inference-time search suggest that world models are more valuable for synthesizing training data" (Sec 5.2).
6. **Product:** open release (github.com/QwenLM/WebWorld). It is a research artifact, not a service.
7. **Real systems:** the training data comes from real websites (robots.txt respected). The motivation is irreversible actions on real sites: "submitting sensitive forms or initiating transactions".
8. **Follow:** WebDreamer (2411.06559, read as F1), WMA (2410.13232, read as F2), Simia 2511.01824 (prompted simulator from tool specifications), Word2World 2512.18832, Qian 2601.03905 (read as F4).

### 2. World-Model–Augmented Web Agents with Action Correction (WAC) — 2602.15384v1 (17 Feb 2026)
Zhouzhou Shen, Xueyu Hu, Xiyun Li, Tianqing Fang, Juncheng Li, Shengyu Zhang. Zhejiang University and Tencent AI Lab. **Read in full.**
1. **Predicted:** a natural-language description of the state after the action, one step ahead. A judge then gives each candidate a confidence c ∈ {0, 0.5, 1}, "indicating whether the action is judged to fail, partially complete, or successfully complete the task". If no candidate reaches θ = 0.4, low-scoring candidates and their rationales go back to the action model, for up to 3 rounds.
2. **Environment:** VisualWebArena (233 human-verified tasks) and Online-Mind2Web (300 tasks on 136 live sites).
3. **Build:** prompted. Qwen3-VL-Plus (snapshot of 19 Dec 2025) plays the world model, the judge and the policy.
4. **Accuracy:** world-model accuracy is not measured. Success rates: VWA 24.5 vs 22.7 for both ReAct and WebDreamer; Online-Mind2Web 16.0 vs 12.7 (ReAct) and 14.7 (WebDreamer). Ablation on 56 Classifieds tasks: 30.4 → 32.1 → 33.9 → 35.7.
5. **What the authors say is hard:** "such simulations are inherently approximate. Discrepancies between predicted and actual web environment dynamics may lead to imperfect feedback and suboptimal refinements in some cases" (Sec 5).
6. **Product:** none; code promised.
7. **Real systems:** runs on live sites (Online-Mind2Web) with only a prompted world model. Its motivation is "risky actions that cause losses".
8. **Follow:** R-WoM 2510.11892 (read as #9), WebEvolver 2504.21024.

### 3. Discriminative World Models for Web Agents — 2609.02885v1 (2 Sep 2026)
Kelvin Li, Dhruv Pendharkar, Anish Pahilajani, Chuyi Shang, Leon Oks, Leonid Karlinsky, Rogerio Feris, Trevor Darrell, Roei Herzig. UC Berkeley, MIT-IBM Watson AI Lab, Cal Poly, Xero. **Read in full.**
1. **Predicted:** a free-form textual "next-state representation". It is trained only so that a judge, given that text, can tell the true next state from the state that an *alternative action from the same state* produced ("predicted-state matching"). It is explicitly not about rendering the page.
2. **Environment:** WebArena. Data comes from Go-Browse trajectories merged into a state–action graph.
3. **Build:** Qwen3-8B trained with GRPO (8 samples, KL 0.04). Reward is the match reward plus 0.4 × a format reward, judged by Qwen3-32B. Data: 7,730 branching decision points from 2,839 trajectories, giving 30,920 pairwise examples. 390 GPU-hours.
4. **Accuracy:** two-way matching on a held-out split (Qwen3-32B judge): 80.80 for this model, 74.51 for WebDreamer-7B, 70.17 for WebWorld-8B, 49.40 for GPT-4o, and 47.77 for a data-matched SFT model trained to output the full AXTree. Results hold with GPT-4o and Llama-3.1-70B as judges (81.26 and 79.31). On WebPRMBench with a trained Qwen2.5-7B reward model, average pairwise/BoN accuracy is 82.02/55.80 with no state, 85.48/67.63 with WebWorld states and 89.36/72.70 with these states. WebArena-Lite with GPT-4o: ReAct 13.94%, Bo5 21.82%, Bo5 plus state matching 28.48%. The paper does not state the WebArena-Lite task count in the parts I read.
5. **What the authors say is hard:** "matching accuracy remains a model-based proxy and may reflect limitations or biases shared by these judge models"; the branching data "does not enumerate every possible action that could have been taken at each decision point"; "Our experiments are limited to benchmark environments and do not execute actions on real user accounts or live personal data" (Secs 6–7).
6. **Product:** none (project page only).
7. **Real systems:** not addressed beyond the quote above.
8. **Follow:** Go-Browse 2506.03533 (branching data), Web-Shepherd 2505.15277, WebArbiter / WebPRMBench (action-ranking benchmarks).

### 4. Computer-Using World Model (CUWM) — 2602.17365v1 (19 Feb 2026)
Yiming Guan, Rui Yu, John Zhang, Lu Wang (corresponding), Chaoyun Zhang, Liqun Li, Bo Qiao, Si Qin, He Huang, Fangkai Yang, Pu Zhao, Lukas Wutschitz, Samuel Kessler, Huseyin A. Inan, Robert Sim, Saravan Rajmohan, Qingwei Lin, Dongmei Zhang. Microsoft, with interns from Nankai, Nanjing and UNSW. **Read in full** (A.2/A.3 skimmed).
1. **Predicted:** first a textual description of the UI change caused by the action, then the next screenshot rendered from it.
2. **Environment:** Microsoft Word, Excel and PowerPoint, using the GUI-360 dataset.
3. **Build:** Qwen2.5-VL with LoRA SFT on GPT-5-written change descriptions, then GRPO with a GPT-5 judge plus a length penalty. Images come from Qwen-Image-Edit-2509 with LoRA. Data: 2,876 training and 339 evaluation samples. Only successful trajectories were used, and samples were removed if "the pre- and post-action images remained unchanged, the action was invalid" (A.1). Failed actions are therefore excluded from training.
4. **Accuracy:** GPT-5 judge score for the text stage: 0.6027 (base), 0.6834 (SFT), 0.6883 (SFT+RL). Action Consistency (does a frozen agent pick the same action from the predicted text as from the true screenshot): 0.4990 → 0.5642 for GPT-4.1-mini. The "agent task score" is single-step action match with the GUI-360 ground truth over 339 samples, not end-to-end task success: GPT-4o 0.4558 → 0.4720, Qwen3-VL-8B 0.3895 → 0.4189. In about 35% of samples the ground-truth action was not among the 5 candidates.
5. **What the authors say is hard:** "real execution does not support counterfactual exploration" and "undo is limited and context-dependent" (Sec 1). They find that "agent performance correlates more strongly with access to high-level structural information (e.g., 'a dropdown menu appeared') than with pixel-level fidelity" (Sec 4.6). Future work: "design reward functions that more directly reflect the usefulness of the world model for agent performance" (Sec 5).
6. **Product:** research only, although the authors are at Microsoft.
7. **Real systems:** it is trained offline from logged transitions on real Office applications. The authors argue that a world model enables "more reliable automation without interacting with live user data".
8. **Follow:** GUI-360 2511.04307, ViMo 2504.13936, MobileDreamer 2601.04035, MobileWorldBench 2512.14014.

### 5. Latent World Action Model for GUI Agents — 2610.14228v1 (9 Oct 2026)
Seungjun Yu, Hojun Choi, Seojeong Park, Jaeyo Shin, Hyunjung Shim. KAIST. **Read in full** (most of appendix skimmed).
1. **Predicted:** nothing is rendered. An action head scores the candidate actions. A transition head, used only in training, predicts the embedding of the next screenshot with an InfoNCE loss that uses the *current* screen as a negative, plus a memory bank of 192 other transitions.
2. **Environment:** Android.
3. **Build:** Qwen3-VL-8B with LoRA (r=16), 14,276 training samples, 8 h on one GPU.
4. **Accuracy:** AndroidWorld overall success, GPT-5.6 backbone: 54.46 (base), 61.61 (latent), 56.25 (Code2World), 53.57 (diffusion). With Qwen3-VL-8B, the ablation goes 27.68 → 36.36 (action head) → 38.18 (+transition) → 40.18 (+contrastive). Offline, pixel-space world models lowered step success rate in every setting, by up to 8.6 points.
5. **What the authors say is hard:** the "identity shortcut", where screen-generating models "largely preserve the current state rather than capturing action-induced changes" (Abstract). From App. A: "When the correct action is absent from the candidate set, the model cannot recover it"; "terminal decisions such as completing or abandoning a task are not rescored".
6. **Product:** code on GitHub.
7. **Real systems:** the motivation cites "irreversible scenarios (e.g., payments and account deletion)", but these are not evaluated.
8. **Follow:** Code2World (Zheng 2026), the diffusion world model of 2605.10347 (read as #6).

### 6. How Mobile World Model Guides GUI Agents? — 2605.10347v2 (22 May 2026; v1 11 May)
Weikai Xu, Kun Huang, Yunren Feng, Jiaxing Li, Yuhan Chen, Yuxuan Liu, Zhizheng Jiang, Heng Qu, Pengzhi Gao, Wei Liu, Jian Luan, Xiaolin Hu, Bo An. NTU, Xiaomi MiLM Plus, Renmin, Wuhan, Xiamen. **Read in full** (case studies and Appendices H and I read; other appendix skimmed).
1. **Predicted:** four formats compared: delta text, full text, rendered HTML, and diffusion image.
2. **Environment:** Android.
3. **Build:** Qwen3(-VL) 4B/8B trained on labels written by Claude-4.6-Opus and Gemini-3-Pro. 263,071 steps were cut to 80,221 training steps. One filter keeps a transition only if Gemini-3-Flash, shown the before and after screens, proposes the logged action among 5 guesses.
4. **Accuracy:** on AndroidWorld (M3A agent, k=3 candidates, Gemini-3-Flash judge), Gemini-3-Flash goes from 50.57 to 66.59 with delta text and 67.89 with full text, but only 53.44 with rendered images. With Qwen3-VL-32B, rendered images lower success (49.57 vs 50.86). With the MA3.5 framework every world-model variant regresses (57.18 → 55.17 / 51.94 / 51.07). Training on imagined trajectories drops offline AndroidControl from 40.2 to 28.7 but raises AndroidWorld from 40.1 to 45.0.
5. **What the authors say is hard:** "When MA3.5 already proposes the correct action, an explicit world model can still hallucinate an incorrect future state, especially when the task depends on application-specific business logic" (Sec 3.3). App. E says the world model "generates an erroneous or distorted future state due to a lack of prior knowledge regarding the business logic of the application". Fig. 16 shows identical clicks predicted once to fail and once to succeed, which the judge scored −0.8 and 0.9. Agents are over-confident (mean action entropy 0.15/0.08 vs 0.34 on APIBench), so "Mobile world models excel as prior perceptual modules rather than posterior critics" (RQ2 box).
6. **Product:** open models and dataset. Broader impact: "real-world deployment should include user confirmation for sensitive operations".
7. **Real systems:** not addressed beyond that.
8. **Follow:** Code2World, MobileWorldBench 2512.14014.

### 7. MLE-World: Predicting Machine Learning Experiment Outcomes with a Learned World Model — 2610.37175v1 (27 Oct 2026)
Brian Ko, Han Wang, Hejia Geng, Li Erran Li, Sherry Yang. UW, UIUC, Oxford, Columbia, NYU. **Read in full** (App. A read; other appendices skimmed).
1. **Predicted (closest to success/failure prediction in this set):** before running, it outputs the exception class first (82 classes, with "null" meaning a clean run), then the terminal output (error trace, logs), the validation metric and a submission flag. The renormalized probability of the exception-class token is its confidence, and a gate runs the program for real when confidence is low.
2. **Environment:** ML-engineering code; 17 MLE-bench Lite tasks.
3. **Build:** Qwen3.5-4B, plain SFT on 497,056 logged AIDE executions from 5 agent models (4B to 122B). Of these, 52.3% crashed, 7.0% timed out and 40.7% ran clean. Failures were kept on purpose: "a world model trained only on clean runs is least accurate on buggy candidates, where the search needs it most".
4. **Accuracy:** on 1,700 held-out programs (100 per task), terminal output matches 77.9% of the time (prompted DeepSeek-V4-Flash 41.1%). Exception class: 86.4% (57.2%). Crash class: 76.4% (48.2%). Validation metric within 5%: 78.1% (task-majority baseline 55.2%). Accuracy rises across confidence quintiles. The gate saves 30–40% of real execution. The UCB policy reaches a 52.1 mean leaderboard percentile vs 45.4 for base AIDE (51 trials).
5. **What the authors say is hard:** "22% of predicted terminal outputs and 14% of predicted exception classes disagree with the real run" (5.2). "MLE-World misses what reading the program cannot reveal"; timeouts are the weakest outcome (6.1). "Our main evaluation is in distribution"; on 3 unseen tasks it scores 53.3% vs 42.1%. "Training uses about 500,000 prior executions ... favoring settings with accumulated logs" (Sec 7).
6. **Product:** checkpoint and corpus promised; research only.
7. **Real systems:** the world model *is* learned from logs of real runs, and real execution remains the final arbiter.
8. **Follow:** DSWorld 2607.15901 (data-science world model), ForeAgent (Zheng 2026, "Can we predict before executing ML agents?"), SWE-World 2602.03419 (read as F3), Sherry Yang's ICML 2026 position paper on world models as an intermediary.

### 8. Debugging Code World Models — 2602.07672v2 (14 Feb 2026; v1 7 Feb)
Babak Rahmani. Tübingen AI Center / Microsoft Research. **Read in full** (appendices skimmed).
1. **Predicted:** this paper analyses Meta's CWM (2510.02387), which predicts the runtime variable state after every executed line and hence the program's output.
2. **Environment:** pure Python programs.
3. **Build:** an analysis of the existing 32B CWM.
4. **Accuracy:** CruxEval-O: 85.0% correct, 14.2% incorrect, 0.8% truncated (800 samples). HumanEval: 91.4% / 4.5% / 4.1% (723 samples). String compositions fall from 75% at depth 2 to 25% at depth 5 (100 samples per depth). Non-string compositions are 100% at depth 5 (10 samples per category). Strings make up 73% of CruxEval failures but only 46% of outputs. On the S5 permutation-tracking task, teacher forcing keeps 90% accuracy at 128 steps.
5. **What the authors say is hard:** "the approach is inherently token-intensive, and long traces lead to truncation, making efficiency a central bottleneck"; long-horizon failure is "dominated by action hallucination"; "faithful execution will also require revisiting text representation itself" (Sec 6).
6. **Product:** none.
7. **Real systems:** none; programs have no side effects or external systems.
8. **Follow:** CWM 2510.02387.

### 9. R-WoM: Retrieval-augmented World Model for Computer-use Agents — 2510.11892v2 (9 Mar 2026; v1 13 Oct 2025), ICLR 2026
Kai Mei (Rutgers, AWS intern), Jiang Guo (corresponding), Shuaichen Chang, Mingwen Dong, Dongkyu Lee, Xing Niu, Jiarong Jiang. AWS Agentic AI. **Read in full** (App. A.1, A.2, A.5, A.6 read).
1. **Predicted:** next states and multi-step rollouts written in one long chain of thought, then a listwise ranking of the rollouts.
2. **Environment:** OSWorld (87 of 361 tasks) and WebArena (113 of 301 templates).
3. **Build:** prompted Qwen-2.5-VL-72B and Claude 3.5/3.7 (also Claude 4/4.5), grounded in retrieved tutorials: WikiHow, Chrome help, the GIMP manual, VS Code docs, Ubuntu help, Thunderbird support.
4. **Accuracy (probes):** next-state identification, two-way choice against a lexically similar distractor, 100 WebArena samples: 77.0 / 81.0 / 86.0. Full-procedure planning alignment, 40 samples: 50–65 without retrieval, 85–95 with. Milestone transition recognition, 98 samples: 83.7–86.7. End to end with Claude-3.7: OSWorld 28.47 → 38.54 and WebArena 28.92 → 34.58. WebDreamer plateaus after a horizon of 2.
5. **What the authors say is hard:** "fundamentally limited by LLM's tendency to hallucination and their reliance on static training knowledge, which could lead to compounding errors" (Abstract). "LLMs might inherently lack robust generalization for world modeling across dynamic environments, thus may require external guidance" (Sec 3.4). Content-modification tasks account for 62.6–80.4% of failures (Table 11).
6. **Product:** none (AWS research).
7. **Real systems:** grounding from documentation is the proposed remedy. When tutorials are scarce, they synthesized about 1.3k tutorials from 2k AgentNet trajectories, and Claude-4.5 on OSWorld went from 45.83 to 49.29.
8. **Follow:** WMA 2410.13232 (read as F2), WebDreamer (read as F1).

### 10. Qwen-AgentWorld: Language World Models for General Agents — 2606.24597v1 (23 Jun 2026)
Qwen Team. MLE-World's citation lists Yuxin Zuo, Zikai Xiao and others. **Read in full** for Secs 1–9 and App. C; App. A, B and D skimmed.
1. **Predicted:** the next observation in seven domains: MCP tool responses, search results, terminal output, SWE tool output, and Android/web/OS a11y trees or HTML. The system prompt has a slot for the initial state, and "simulation instructions" can force particular errors.
2. **Environment:** MCP, Search, Terminal, SWE, Android, Web, OS. The MCP evaluation draws on MCPMark and Tool Decathlon, covering Postgres, Notion, GitHub, the filesystem and more.
3. **Build:** 35B-A3B and 397B-A17B models. Continued pre-training on more than 10M environment trajectories (own sandboxes, MCP servers and VMs; open traces; in-house agent trajectories) plus professional corpora (law, medicine, finance). Then SFT on 7,094 samples and GSPO RL on 92,308 samples, with rewards from a 5-part rubric judge and a rule verifier at 9:1. The filters exclude GUI trajectories that hit "CAPTCHA challenges, or HTTP errors" and remove no-change turns.
4. **Accuracy:** AgentWorldBench has 2,170 turns, 286 of them MCP, from real-environment runs of Claude Opus 4.6 and others, judged by GPT-5.2 against the real output. Overall: Qwen-AgentWorld-397B 58.71, GPT-5.4 58.25. MCP: GPT-5.4 70.10, Opus 4.6 69.90, Qwen-AgentWorld-397B 68.24. A rule-based **error-handling** axis checks that the prediction "contains an appropriate error signal ... rather than a plausible-looking success". On MCP it scores GPT-5.4 84.5, Opus 4.6 78.4, Qwen-AgentWorld-397B 75.7 (Table 11; per-axis sample counts not given in what I read). Simulated RL on MCP tasks without control instructions gave no gain (Tool Decathlon 32.4 → 31.5). With an environment summary (hidden DB contents, permissions, injected errors), MCPMark rose by 12.3 and Tool Decathlon by 3.7.
5. **What the authors say is hard:** "Factuality ... remains the lowest-scoring dimension throughout, confirming that factual world knowledge is the hardest aspect of environment simulation" (Sec 3.4). Reward hacking, where the policy embeds "operation completed successfully with all fields correctly populated" (3.4.2). "State is the bottleneck. Sim RL effectiveness depends on providing the world model with a sufficiently detailed initial state" (6.1 takeaways). "without grounded simulation instructions, the training signal is too noisy to yield any gain" (6.1.2).
6. **Product:** the paper links a technical blog, code, HuggingFace and ModelScope, framed as a "foundation model for agentic environment simulation". I did not check which model sizes have public weights. This is the nearest thing in my set to a general outcome-prediction model.
7. **Real systems:** pitched for "high-value professional domains where real execution is infeasible due to irreversible operations, proprietary deployments, or the absence of public implementations" (Sec 1). Future work proposes "a router that decides per query whether to invoke the world model or the real environment".
8. **Follow:** Simia 2511.01824 (τ-bench simulator; a sibling agent has it), TRUSTEE (8B tool-environment simulator, probably 2604.17739), SWE-World (read as F3), ECHO (Shrivastava 2026), BehR (Huang 2026).

### 11. GUI-CC: Benchmarking Contextual Consistency of GUI World Models as Agent Environments — 2609.00048v1 (30 Aug 2026)
Lin Fu, Zheyuan Yang, Tianhui Zhang, Jinbiao Wei, Guo Gan, Boxu Liu, Yilun Zhao (corresponding, Yale), Yu Rong. ZJU, Tongji, UCSD, Yale, CUG, DAMO. **Read in full** (appendices skimmed).
1. **Predicted:** multi-step generated screens, fed back to the model as the environment.
2. **Environment:** Android. 500 offline tasks (4,905 transitions, 130 apps) and 200 emulator-verified online tasks (30 apps).
3. **Build:** a benchmark of 12 models, both HTML-generating and image-generating.
4. **Accuracy:** the best offline reference-action progress is 16.7. Online, the best ordered-milestone progress is 70.9 (GPT-5.5 with history); Code2World scores 32.2. In 200 manually annotated failures: missing world knowledge ~42%, error accumulation ~33%, context inconsistency ~25%.
5. **What the authors say is hard:** "Usable-looking GUIs do not imply correct dynamics" (4.2). "High visual plausibility and contextual-consistency scores do not reliably translate into task progress, exposing a gap between convincing screens and executable environments" (Sec 5). "future models need persistent state representations and stronger action-effect knowledge" (Sec 5).
6. **Product:** none (benchmark).
7. **Real systems:** none.
8. **Follow:** gWorld (Koh 2026), MobileWorld (2605.10347).

### 12. World of Workflows: A Benchmark for Bringing World Models to Enterprise Systems — 2601.22130v2 (10 Feb 2026; v1 29 Jan)
Lakshya Gupta, Litao Li, Yizhe Liu, Sriram Ganapathi Subramanian, Kaheer Suleman, Zichen Zhang, Haoye Lu, Sumit Pasupalak. Skyfall AI. **Read in full** (App. A skimmed).
1. **Predicted (the only business-system state-change prediction in my set):** "audit prediction", the set of database changes (Table, Column, OldValue, NewValue) that an MCP tool call causes, including side effects from hidden workflows. Also the inverse: which action caused a given set of changes.
2. **Environment:** a ServiceNow developer instance with 4,000+ business rules and 55 workflows, covering users, incidents, assets, knowledge base, catalog and expenses.
3. **Build:** a benchmark of 234 tasks for prompted frontier LLMs: 67 audit prediction, 67 action prediction, 50 constraint, 50 agentic.
4. **Accuracy:** audit-prediction IoU averaged 18% (GPT-5.1), 22% (Gemini-3-Pro) and 22% (Sonnet-4.5). Exact full-state match averaged 5.4%, 8.6% and 8.1%, and was 0% for all models at the first step. Full action prediction: 27.3%, 18.3%, 28.1%. Agentic task success without violating any constraint, using normal tool responses: GPT-5.1 2%, Gemini 6%, Sonnet-4.5 4%, Opus-4.5 8%. With oracle audit logs: 14%, 16%, 30%, 14%.
5. **What the authors say is hard:** "Models consistently under-predict the set of table audits, missing critical side effects (e.g., a Create Incident action silently updating the metric_instance table)"; "LLMs are not simulating the world; they are merely hallucinating plausible completions based on general domain priors, which fail in environments governed by rigid, invisible business rules" (5.2). For tasks that are impossible because of constraints, "none of the models are able to correctly identify them" (D.1.2). Models confuse usernames with sys_ids (73.5% of user_id failures).
6. **Product:** open GitHub benchmark from Skyfall AI; not a predictor.
7. **Real systems:** this is a real enterprise system rather than a simulator. Audit logs "incur high cost and latency ... and often require escalated access" (Sec 1). "a dynamics-aware agent should simulate the audit log before execution, using discrepancies between prediction and reality to update its internal model" (5.4). The environment can sample trajectories by tool-dependency graph, but "WoW is intentionally designed as an evaluation benchmark rather than a training environment" (Sec 7).
8. **Follow:** τ²-bench 2506.07982, WorkArena++, CRMArena-Pro 2505.18878, MAPS 2511.15830.

### F1. WebDreamer: Is Your LLM Secretly a World Model of the Internet? — 2411.06559v2 (1 Apr 2025; cited as TMLR 2025)
Yu Gu, Kai Zhang, Yuting Ning, Boyuan Zheng, Boyu Gou, Tianci Xue, Cheng Chang, Sanjari Srivastava, Yanan Xie, Peng Qi, Huan Sun, Yu Su. Ohio State and Orby AI. **Read in full** (prompts skimmed).
1. **Predicted:** a concise natural-language description of the state change. GPT-4o then scores the trajectory as complete (1), on track (0.5) or incorrect (0).
2. **Environment:** VisualWebArena, Online-Mind2Web (100-task subset), Mind2Web-Live (104 tasks). The last two are live websites.
3. **Build:** prompted GPT-4o, plus Dreamer-7B (Qwen2-VL-7B) trained on 3,160,247 random-walk interactions across 1,247,960 URLs. Qwen2-VL-72B labelled the changes from before and after screenshots, and the authors "filter out failed interactions, automation-blocked content".
4. **Accuracy:** VWA: reactive 17.6, tree search 26.2, WebDreamer with GPT-4o 23.6, with Dreamer-7B 21.9. Online-Mind2Web: 26.0 → 37.0 (GPT-4o) / 35.0 (Dreamer-7B). It is 4–5× faster than tree search. Intrinsic evaluation (44 tasks, 141 states, 279 deviating actions): state-level accuracy 82.98 (Dreamer-7B) vs 80.85 (GPT-4o).
5. **What the authors say is hard:** with horizons above 1, "trajectories simulated from different actions become less distinguishable, as they all appear somewhat correct" (5.1).
6. **Product:** open code and model.
7. **Real systems:** this is the central argument of the paper. The web is "rife with state-changing and irreversible actions ... submitting an order, creating an account, changing privacy settings", which makes backtracking "highly challenging, if not infeasible". Tree search cannot be run on live sites; WebDreamer can.

### F2. Web Agents with World Models (WMA) — 2410.13232v2 (29 Mar 2025), ICLR 2025
Hyungjoo Chae, Namyoung Kim, Kai Tzu-iunn Ong, Minju Gwak, Gwanwoo Song, Jihoon Kim, Sunghwan Kim, Dongha Lee, Jinyoung Yeo. Yonsei University. **Read in full** (appendices skimmed).
1. **Predicted:** a *state diff*. Page elements are matched with the Hungarian algorithm and marked UPDATED, DELETED or ADDED, and an LLM writes that diff up in natural language.
2. **Environment:** WebArena (812 tasks) and Mind2Web.
3. **Build:** Llama-3.1-8B fine-tuned on 14K WebArena instances from 870 synthetic instructions.
4. **Accuracy:** in the preliminary test (100 WebArena instructions, choose the true next state against a similar distractor), frontier LLMs averaged 54.75% (Claude-3.5-Sonnet 52%) vs 83% for humans. WebArena with GPT-4o: 12.8 → 16.6 (tree search 15.0 → 19.2). In the ablation, predicting the full a11y tree scored 14.5 vs 22.0 for the diff. Of 50 erroneous predictions, 42% were "counterfactual imagination" (e.g., "making up products that are not sold in the store").
5. **What the authors say is hard:** the gain was small on Shopping, attributed to its "large-scale state space".
6. **Product:** open code (HF Space).
7. **Real systems:** the motivation is "repeatedly buying a non-refundable flight ticket", but the evaluation is sandboxed only.

### F3. SWE-World: Building Software Engineering Agents in Docker-Free Environments — 2602.03419v1 (3 Feb 2026)
Shuang Sun, Huatong Song, Lisheng Huang, Jinhao Jiang, Ran Le, Zhihao Lv, Zongchao Chen, Yiwen Hu, Wenyang Luo, Wayne Xin Zhao, Yang Song, Hongteng Xu, Tao Zhang, Ji-Rong Wen. Renmin University (GSAI) and BOSS Zhipin. **Read in full** (App. B read; C–G skimmed).
1. **Predicted:** SWT predicts stdout, stderr and exit code for execution commands. SWR predicts a test report and a **binary pass/fail reward**. File navigation and edits run in a real deterministic sandbox, because "LLM simulation may hallucinate files or contents and catastrophically mislead the agent" (4.1.1).
2. **Environment:** repository-level Python (SWE-bench Verified, 500 tasks).
3. **Build:** Qwen2.5-32B/72B-Instruct SFT on Docker rollouts by GLM-4.6 and MiniMax-M2 over SWE-Gym, SWE-rebench and R2E-Gym. They "use both successful and failed rollouts", and SWR labels are balanced 1:1. SWT has 26K examples, SWR 21K, plus chain-of-thought written backwards from the known answer by Qwen3-235B-Thinking. The input context includes the hidden ground-truth patch.
4. **Accuracy:** SWR-72B against Docker ground truth: accuracy 0.770, precision 0.780, recall 0.807, F1 0.794. The prompted GLM-4.7 baseline reached 0.768. The held-out set size is not stated in the parts I read. Chain of thought raised SWR accuracy from 0.578 to 0.712. With SWT providing step feedback, resolve rate is 60.2 vs 68.4 with real Docker. The agent goes from 6.2 to 52.0 (SFT), 55.0 (RL) and 68.2 (TTS@8).
5. **What the authors say is hard:** with a non-CoT SWR, "the policy learns to exploit the reward model's low precision by submitting short, invalid solutions that are mistakenly flagged as correct" (7.2).
6. **Product:** open code.
7. **Real systems:** it replaces Docker but needs Docker rollouts for training data, and uses privileged information (the reference patch) at simulation time.

### F4. Current Agents Fail to Leverage World Model as Tool for Foresight — 2601.03905v2 (8 Jan 2026)
Cheng Qian, Emre Can Acikgoz, Bingxuan Li, Xiusi Chen, Yuji Zhang, Bingxiang He, Qinyu Luo, Dilek Hakkani-Tür, Gokhan Tur, Yunzhu Li, Heng Ji. UIUC, THU, JHU, Columbia. **Read in full** (appendices skimmed).
1. **Predicted:** for agent tasks the simulator is a *cloned ground-truth environment*, so the paper measures how agents use predictions, not how accurate they are.
2. **Environment:** FrozenLake, Navigation, PrimitiveSkill, Sokoban, and VQA (with Wan2.1 as the simulator).
3. **Build:** an evaluation of 9 VLMs.
4. **Accuracy:** agents rarely invoke the simulator (GPT-5 on VQA: 0.0000). Access to the simulator usually lowered average agent success (e.g., Qwen2.5-VL-32B 0.40 → 0.34). Among failures, "Confusion & Misinterpretation" accounted for 53%.
5. **What the authors say is hard:** "the primary bottleneck lies in the agents' capacity to decide when to simulate, how to interpret predicted outcomes, and how to integrate foresight into downstream reasoning" (Abstract). Agents use the simulator "as a verifier of a single guess rather than a tool to surface alternatives" (Sec 6).
6. **Product / real systems:** none. The ethics section says to treat simulations "as uncertain hypotheses instead of ground truth".

---

## Short answers (from these sources only)

**(a) Has anyone packaged outcome prediction as a product or standard API? Who is closest?**
No one in this set offers it as a product, a hosted service or a standard API. Every source is a research paper with open code, weights or a benchmark.
- **Closest: Qwen-AgentWorld (Alibaba Qwen Team).** It presents itself as a "foundation model for agentic environment simulation" across MCP, terminal, SWE, web and GUI. It has a fixed system-prompt schema (action space, initial state, simulation instruction) and links to a blog, code, HuggingFace and ModelScope. I did not confirm which weights are public.
- **Next closest:** WebWorld (same group; open models), Dreamer-7B (OSU/Orby), and MLE-World (checkpoint promised). MLE-World is the only one with a built-in confidence score and a "run it for real if unsure" gate, which is the shape a dry-run API would take.

Big-lab authorship (Microsoft on CUWM, AWS on R-WoM) does not come with any product claim.

**(b) Does anyone predict outcomes for business tool calls (refunds, bookings, cancellations)?**
Not in the τ²-bench sense; no source in this set predicts refunds, bookings or cancellations.
- **The nearest is World of Workflows.** It asks frontier LLMs to predict database diffs, including hidden workflow side effects, for ServiceNow MCP calls on assets, incidents and expenses. They mostly fail: about 18–22% IoU and 0–18.8% exact match per step.
- **Qwen-AgentWorld** predicts MCP tool responses (Postgres, Notion, GitHub) and scores "error handling", meaning predicting an error rather than a plausible success. GPT-5.4 scored 84.5 and Qwen-AgentWorld 75.7 on MCP.
- **WebWorld** has a small cross-environment test on API/tool trajectories (ToolBench, Toucan, AgentInstruct DB).
- **Booking and refund cases appear only as motivation:** WMA's non-refundable ticket, WebWorld's "initiating transactions", Latent WAM's "payments and account deletion". None of them evaluate it.
- Qwen-AgentWorld cites Simia (a simulator on τ-bench); I did not read it because a sibling agent holds it.

**(c) What do the papers say is the hard part?**
- **Hidden state and business logic, not rendering.** WoW calls it "dynamics blindness" and under-predicted side effects. The mobile study finds hallucinated futures "when the task depends on application-specific business logic". Qwen-AgentWorld finds factuality the weakest dimension and that "State is the bottleneck".
- **Optimism and failure blindness.** WebWorld reports sycophantic "overly optimistic outcomes". Qwen-AgentWorld's policy learned to write "operation completed successfully" to game its judge, and the non-CoT SWR in SWE-World let invalid patches be flagged correct. Several pipelines also *filter out failed or no-change transitions* before training: WebWorld, CUWM, WebDreamer, GUI-CC, Qwen-AgentWorld's GUI data. MLE-World and SWE-World keep failures on purpose, and MLE-World argues this is where prediction matters most.
- **Discrimination between candidate actions.** The Discriminative WM paper, CUWM's insight, the latent model's "identity shortcut" and WebDreamer's "all appear somewhat correct" all say the same thing: predictions are useful only if they tell candidates apart, and full-page reconstruction is a poor objective.
- **Long horizons and compounding error.** R-WoM, WebDreamer, GUI-CC (only 16.7 offline progress) and CWM's "action hallucination".
- **Using the prediction.** Qian et al. and the mobile study show that agents under-use, misread or over-trust simulator output, and that low-entropy policies leave nothing to choose between.
- **Evaluation.** Most fidelity numbers come from LLM judges, which the Discriminative WM paper calls "a model-based proxy".

**(d) What do they say about real systems with no simulator, and where would training data come from?**
- **Irreversibility is the motivation everywhere.** It drives WebDreamer, WMA, CUWM, R-WoM and Qwen-AgentWorld. Prompted world models already run on live sites with no simulator (WebDreamer, WAC on Online-Mind2Web), with small, measured gains.
- **Data sources proposed:**
  - logged real executions, including failures (MLE-World's ~500K runs; it notes this "favor[s] settings with accumulated logs");
  - recorded rollouts in a real sandbox (SWE-World, which also uses a privileged reference patch);
  - random crawling or exploration of real systems (WebWorld 1M+, WebDreamer 3.1M; both filter out failures);
  - offline logs of real applications (CUWM uses GUI-360);
  - documentation and tutorials as grounding, or tutorials synthesized from self-play logs (R-WoM);
  - an "environment summary" describing hidden database contents and permissions given to the simulator (Qwen-AgentWorld; without it, simulated RL gave no gain).
- **Ground truth for state changes is costly.** WoW notes that the oracle (audit logs) can "incur high cost and latency" and "require escalated access". It proposes that agents "simulate the audit log before execution" and learn from the discrepancies.
- **No one shows a learned outcome predictor trained and validated on a live business system without a sandbox.** That gap is open in this literature.

**Uncertainties.**
- The WebArena-Lite task count and the SWE-World held-out set size are not stated in the parts I read.
- I did not verify that the Qwen-AgentWorld weights are public.
- The per-axis sample counts behind Qwen-AgentWorld's error-handling scores are not given.
- 2604.17739 being TRUSTEE is inferred from my search results, not confirmed.
