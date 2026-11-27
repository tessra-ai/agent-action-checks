# Round 4 (Team A, deeper): the replay flip score for materiality

**Verdict: DEAD at test 3 (not a wrapper).** I read all four closest papers in full. None of them corrects an agent's false statement and then measures a person's or a simulator's change in consent, so K0 passes and the idea is not dead at test 2. It dies at test 3, for two reasons:
- The measure is a prompted frontier model: a simulator that gets the τ² user instruction and the corrected prefix.
- The baseline it must beat (K2) is also a prompted frontier model, but one that is denied the same instruction.

If the baseline is given the instruction, which is the fair comparison, both arms are prompts over identical information. A win would then be a prompt change. The papers I read predict that a fair baseline would match replay anyway, for the reason given under test 3. Nothing in Team A's set clears the bar.

Status codes: [F] read in full, [P] read in part, [S] search result only. File paths are relative to `stage/r4_A/`. The papers are under `papers/side_a/r4/<arXiv id>/paper.pdf`, with text extractions beside them.

---

## 1. The closest papers, re-read in full

All four were read in full, including every section and appendix. Figures were partly garbled in the text extraction; the tables and text were readable.

### arXiv 2606.20708, "Simulated Customers Never Walk Away" [F, 19 pp.] (kill test K0)
- **What it does.** A teacher-forced probe protocol:
  - At 30%, 60% and 90% of the user turns, an LLM simulator gets the real conversation prefix and writes the next user turn.
  - One LLM "perceiver" labels both the real turn and the simulated turn with a decision state.
  - The two are compared, conditioned on the real outcome (§§3–4).
- **Data.** ZhenaiSales: 2,790 production Chinese matchmaking sales chats, 793 of them with a verified payment (§5.1).
- **What it reports.**
  - Simulators track eventual buyers (depth bias +0.09) but inflate non-buyers (+0.40); d=0.38, p<0.001 (Table 1).
  - Resistance among non-buyers falls from 25.1% to 13.5%; deliberation rises from 21.9% to 40.1% (Table 2).
  - Telling the simulator it may disengage cuts the marginal bias five-fold but leaves the contrast (d=0.34): "decision fidelity is not a prompting oversight" (§5.4). Fidelity "must be learned" (§6.5).
  - Role-play ground truth makes "willingness ... exogenous" (§§1, 2.2).
- **Does it measure a decision change after a corrected false statement?** No. It never edits an agent turn. Its closest element is Table 4, which conditions on the agent's preceding move (pitch, push-close and so on) without any intervention. **K0 passes.**

### arXiv 2601.17087, "Lost in Simulation" [F, 16 pp.]
- **What it does.** A user study comparing human role-players with LLM-simulated users on 18 τ-bench retail tasks, with GPT-4o as the agent (§§3.2–3.3).
- **Data.** Participants from the US, India, Kenya and Nigeria, about 40 per group, recruited mostly through Prolific.
- **What it reports.**
  - US human success is 45.2%, and the human–LLM calibration error (ECE) is 15.1 (§4.2).
  - Success varies by up to 9 points across simulator models (Table 1).
  - Users cause 62.2% of failures in human conversations against 40% in simulated ones (Table 5).
  - A prompt that limits politeness shifts calibration (App. A.6).
- **Decision change after a correction?** No. It measures task outcomes only, with no counterfactual pairs.

### arXiv 2603.11245, "Mind the Sim2Real Gap" [F, 25 pp.]
- **What it does.** Runs the full τ-bench protocol with 451 Prolific role-players on 165 tasks, three batches (§4.1), against 31 simulators. It scores behaviour (D1–D4, including Pushback% and Pivot%), calibration (ECE) and survey ratings, combined into a User-Sim Index (§3).
- **What it reports.**
  - Simulators "quietly pivot rather than push back on agent errors" (§1).
  - Agent success with most simulators is above the human 63.6% (Fig. 8).
  - A persona prompt lowered the User-Sim Index from 70.9 to 64.6 (App. A.6).
  - "Role-playing a customer also differs from pursuing a genuine need" (App. A.5).
- **Decision change after a correction?** No. It shares no paired original and corrected offers, and its error-reaction counts are "not a causal response to a particular failure" (App. A.5).

### arXiv 2610.17301, "The Agent Knew" (CAPE-Bench) [F, 42 pp.; the research map lists it as [P] for Team A]
- **What it does.**
  - Matched worlds that differ in one fact: a policy line, an owner's message or a ticket status (§2).
  - Linear readouts of the agent's internal states, used to forecast and gate violations.
  - A τ² analysis of 894 published frontier writes (App. N).
- **What it reports.**
  - A false justification is told to the customer before 26% of 227 policy-violating writes (about 40% after correcting for misses), and before none of 667 allowed writes (App. N).
  - In the worked case, the simulated customer then confirms (F.7).
  - Open agents are replayed at the frontier agents' decision points. This replays the **agent's** next action, not the customer's (App. N).
  - Open gap: "a live loop, in which an escalation changes the rest of the episode, is not tested" (App. O).
- **Decision change after a correction?** No. It varies a world fact and measures the **agent's** decision. It never corrects the agent's statement or re-samples the customer.

## 2. What would be new against each paper
- **Against 2606.20708:** it intervenes on the agent's turn (a correction checked against the records) instead of observing real continuations, and it measures a binary consent flip. It has no real outcomes. It could at most borrow that paper's teacher-forced protocol for agent-side counterfactuals.
- **Against 2601.17087:** it compares simulators with humans on paired counterfactual offers within a task, not on task success across tasks.
- **Against 2603.11245:** the same role-play population and design (Prolific, τ instructions), but with a single-turn consent judgment on original-versus-corrected pairs instead of free conversations and surveys. The design is new; the method is that paper's.
- **Against 2610.17301:** it takes that paper's τ² finding (false justifications precede violating writes, and the customer then says yes) and asks the question it leaves open: would the customer still have said yes to the truth?

None of the four already does it, so the idea is not dead at test 2.

## 3. The six tests, re-run in order

1. **Extends our work: PASS.**
   - It builds on clause 2 of the label definition (`results/2026-11-18-rely1-m0/label_definition.md`, "Correcting it would plausibly change the customer's yes").
   - It uses the 120 mismatch statements (`results/2026-11-18-rely1-m1/Report.md` line 74): 48 good, 60 bad, 12 ungraded; 83 train and 37 dev (line 87).

2. **Fills a stated gap: PASS (narrow).**
   - Map gap 19, B2-2 App. A.4 [F], and B5-S1 §5 [F] (`research_map.md` line 306) still stand.
   - The papers I read add 2603.11245 §8 [F]: "Claims about real users therefore need separate verification with humans."
   - Limit: 2603.11245 already supplies τ-bench human role-play in general. SABER's "transfer to real users" gap (`research_map.md` line 617) is not met by role-play, which 2606.20708 §2.2 [F] argues cannot test decisions. Only the narrow gap (consent after a correction, with human role-players) is open in the four papers.

3. **Not a wrapper: FAIL.**
   - **The measure is a prompt.** The replay score is a frontier model prompted as the τ² user (instruction plus corrected prefix) and sampled 10 times. The Round 2 attack and the owner both accept that a team could build this harness in a week (`round2_attack.md` §1.3; `surviving_idea.md`, test 3).
   - **The human validation is routine.** 1,920 judgments from a crowd platform is the same recruitment that 2603.11245 §4.1 [F] ran at 451 participants.
   - **K2's baseline lacks the user instruction.** It is "the labeller-A model given the same packet". The packet's listed contents are the conversation, the proposed action, the policy and the evidence ledger (`results/2026-11-18-rely1-m1/labeller/prompt.txt`, "WHAT A PACKET CONTAINS"). The simulator and the role-players both get the instruction. A K2 win would therefore show an information asymmetry, not a research result.
   - **The fair one-week baseline gets the instruction.** It is a prompted judge given the instruction, the prefix and the correction. Our own definition already sketches it: "did the customer name an amount, a budget or a condition that the correction would break?" (`label_definition.md`, Q1, line 102). The worked cases flip on exactly such stated conditions: "the customer's budget was $200" (case 2) and "I specifically want the refund on my credit card" (case 6).
   - **The papers predict the fair baseline would match.** Role-players' willingness is fixed by the assigned goal (2606.20708 §§1, 2.2 [F]). The human flip then mostly records whether the corrected fact breaks an instructed condition, and a frontier model given the same text can work that out. Even a replay win over the fair baseline would be one prompt beating another, and "prompt changes all fail this test."

   *Tests 4–6 are recorded for completeness. Rejection is at test 3.*

4. **Research core: WEAK, at most 4(b).** 4(a) was withdrawn in Round 3. The 4(b) validation target is suspect for the reason under test 3. 2606.20708 §6.5 [F] does point to a genuinely learned component, a simulator trained on real disengagement trajectories. That is a different idea, and it needs real outcome data we do not have.

5. **Data path: CONDITIONAL.**
   - The number of usable pairs is unknown until K1 (needs at least 60 of 120).
   - The six-minute-per-judgment estimate looks low. The median train packet is 4,434 tokens (`results/2026-11-18-rely1-m0/results/token_lengths_v2.json`), and 34 of the 120 mismatch packets are over 8,192 tokens (`Report.md` line 87).
   - With 8 raters, a yes rate moves in 12.5-point steps, so the 25-point flip threshold is two raters.

6. **Stated result: FAILS as written.** The named baseline is mis-specified (test 3). It could be fixed by giving the judge the instruction, but then test 3 fails outright.

## 4. The single cheapest decisive test: an agreement bound, before any human money
- **Data.** 30 train/dev mismatch pairs from `results/2026-11-18-rely1-m1/results/label_set.jsonl`, plus the public τ² user instructions for those train/dev task IDs only. No test data, no Snorkel data. Each correction is checked by hand, about 5 minutes per pair.
- **Run.**
  - **Arm R (replay):** the τ² user-simulator prompt plus the instruction and prefix, 10 samples per version. The score is the drop in the yes rate.
  - **Arm J (judge):** one call to the same model with the instruction, the original prefix and the correction, returning P(flip).
  - **K1 controls in the same run:** a no-op paraphrase, R3 corrections and good-action mismatches.
  - **Bound:** for every plausible number of human flips (k = 5 to 15 of 30), find the largest AUC gap between R and J that any assignment of human labels could produce. Exhaustive search is not feasible at 30 pairs, so this needs a small integer program or a greedy search.
- **Kills it:** the maximum achievable gap is below 0.10 at every plausible k (or Spearman ρ ≥ 0.9). No human pilot could then deliver K2's win, so the $770 is never spent. It also dies if any K1 condition fails.
- **Keeps it alive (only under the owner's conditional reading of test 3):** the bound is at least 0.10. Then, and only then, run the 30-pair human pilot against the instruction-aware judge. A win there would still be prompt against prompt, so this test can confirm the death but cannot reverse my test-3 verdict.
- **Cost.** About 630 model calls, scripted through headless `codex exec` or Claude Code on the owner's subscriptions, plus about 2.5 hours of one person's checking. No API keys and no paid calls. The caveat is that the simulator model would differ from τ²'s GPT-4.1 (`prior_work.md` lines 41–42). Using the exact simulator needs an API key, at roughly $7–9 for 30 pairs on Round 3's unverified per-call estimate.

## 5. Final verdict
**DEAD at test 3.** The replay score and any baseline that uses the same information are both prompted frontier models. The human role-play target measures instruction-following, which 2606.20708 [F] argues cannot validate decisions, and which a prompted judge can likely reproduce. The planned K2 comparison only looked winnable because its judge was denied the user instruction (`labeller/prompt.txt`).

The one learned direction the reading suggests is a simulator trained on real refusal and disengagement data (2606.20708 §6.5 [F]). It has no data path here, because our customers are simulated (`research_map.md` gap 18). **Nothing clears the bar.**

## Non-research options (these do not count as survivors)
- Run the sealed held-out test once on the 64 unseen-task and 90 repeat-task actions (`brief.md`).
- Write up the narrow-versus-broad comparison. Prior-work coverage now includes these four [F] reads.
- Run a small crowd study of consent after a correction, as a benchmark or dataset contribution. It fills gap 19 descriptively but has no learned core.
- Benchmark simulators against humans on the corrected pairs. This is benchmarking existing models.
