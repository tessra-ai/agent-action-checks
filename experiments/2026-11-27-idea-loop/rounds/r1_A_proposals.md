# Round 1 proposals: Team A

**Verdict.** One idea narrowly clears all six tests: idea 1, a measure of materiality built by replaying the conversation with the simulated customer. It is the only idea here with a learned or validated core that a frontier-model prompt does not already supply. Its weakest points are test 3 (a one-week replay harness is glue code; the research is in validating it) and simulator fidelity. If the $5 kill test below fails, my answer is "no idea clears the bar." The other four ideas fail at test 3 or test 5.

Status codes: [F] means read in full, [P] read in part, [S] a search result only, not read. Source IDs are the research map's, with "A:" or "B:" for the team that wrote the row.

---

## Idea 1. Materiality measured by replay: does correcting the statement change the simulated customer's yes?

**Tests**

1. **Extends our work: pass.** It builds on the written definition of a material contradiction. Its clause 2 is "correcting it would plausibly change the customer's yes" (`results/2026-11-18-rely1-m0/label_definition.md`). It also uses the 380 labelled statements and the 11 bad actions that executed on a false statement.
2. **Fills a stated gap: pass.**
   - A:B2-3 Limitations [F]: "errors that both judges share cannot be fixed by any serial cascade." Our fallback layer is the same pair of models that made the labels (`post.md`, "One caution").
   - A:B2-2 App. A.4 [F]: "Future work should use multiple human annotators … examine uncertainty near authorization boundaries."
   - A:B2-5 §6 [F]: "graded gating weighted by operational risk is a natural extension."
3. **Not a wrapper: borderline pass.** A team could build the replay harness in a week. What it could not produce in a week is a materiality measure that is checked against people and has evidence that it is not simulator noise. If the deliverable is only "we replayed it", this fails.
4. **Research core: pass, (b).** It is a new measure with a way to validate it. Its labels are then the training target for a small model (stage 2, below).
   - It also bears on (a). The two frontier labellers split on materiality: both said yes on 21 of the 34 statements where either did (`results/2026-11-18-rely1-m1/results/labeller_comparison.json`). P148.S2 got a yes from A and "not sure" from B (`results/2026-11-20-uncaught-38/Report.md`).
5. **Data path: pass.**
   - **Data.**
     - The 174 train and dev actions are τ² tasks whose user instructions are public, so the τ² simulator can be rerun on them.
     - Snorkel's 500 conversations have instructions identical to `tasks.json`, minus the 110 unseen-task rows (`results/2026-11-18-rely1-m3-candidate-data/Report.md`).
     - The 232 value swaps the pilot made by script (`results/2026-11-18-rely1-m1/kev_pilot_plan.md`) can be used as interventions. The label comes from what the simulator does, not from a model's opinion. That answers the "more planted examples" objection for script-made swaps, but not for model-written rewrites.
   - **Labelling.** For each statement, cut the conversation at the customer's reply to the proposal. Replace the statement with its record-true version, sample the simulator about 5 times, and record P(yes).
   - **Cost.** About 3k tokens per simulator call, so roughly $1 to $3 per 1,000 rollouts on GPT-4.1.
   - **Validation.** The 64- and 35-item review sheets already built for the owner and a second person (`results/2026-11-18-rely1-m1/Report.md`), at $0 if they answer.
6. **Stated result: pass.** "Replay flip-rate labels beat the labellers' consensus flag on precision at equal recall for bad actions (older good/bad rulings) among the 120 record-contradicted ('mismatch') statements." A win is at least 5 more bad actions caught with no more good actions stopped. This is confirmed on the sealed test set only once.
   - Stage 2: "Kev-4B trained on replay labels beats stock Jev's 0.926 statement AUC against person labels." A win is an AUC difference whose task-bootstrap CI excludes 0.

**Evidence for**
- The consensus is noisy on exactly this clause (labeller_comparison.json, above).
- R6 in `label_definition.md` already treats a customer echo as evidence of reliance. Replay measures reliance directly.
- The anchor's yes rested on "second cheapest" (`results/2026-10-28-claims-check/Report.md`).
- A:B1-2 §4.1 [F] (B: read in part): a judge's false-statement rate of 26% of 227 rises to "about 40%" after correction. Judges undercount these cases.
- B1-2 is also the closest prior method. CAPE-Bench pairs two worlds that "differ in one fact" (A:B1-2 §2 [F]). It changes a world fact, not the agent's statement, and does not measure the user's yes.

**Evidence against**
- The simulator is not a customer. The GPT-4.1 user simulator errs in 47 of 100 airline conversations (A:B5-S1 Table 2 [F]).
- "Lost in Simulation" (arXiv 2601.17087 [S]) reports that simulated users are unreliable proxies for humans. Materiality to a simulator may only measure how compliant the simulator is.
- Small n: 21 consensus positives.
- My single web search found no prior use of counterfactual replay to label materiality. One search is not a prior-work check.

**Cheapest kill test (about $5, train and dev only)**
- **Set.** The 21 consensus material contradictions, plus 21 matched controls: contradicted but not material (R3 "truth is better for the customer" cases, e.g. worked case 7), and true statements.
- **Run.** Unchanged and corrected versions, 5 simulator samples each.
- **Kill if any of these holds:**
  - unchanged replays give yes below 80% (too noisy);
  - fewer than a third of the corrected material contradictions flip;
  - the flip rate on material contradictions minus the flip rate on controls is under 20 points;
  - R3 controls flip as often as material contradictions.

---

## Idea 2. A fair small-model test: Kev fine-tuned on natural writes from WRIT-2K and Snorkel, with code-checked contradiction labels

1. **Extends our work: pass.** It builds on the failed Kev-4B fine-tune.
2. **Fills a stated gap: pass.**
   - A:B4-B1 [F]: "With 400 records, the gain on the example workload was inside the noise."
   - A:B2-3 App. A [F]: for open decision models, "their calibration under escalation remain untested."
3. **Not a wrapper: pass.** Trained weights.
4. **Research core: pass, (b).**
5. **Data path: FAILS.**
   - The writes exist: 936 airline writes in WRIT-2K (974 trajectories after the exclusion) and 258 in Snorkel before the unseen rows are dropped (m3 `Report.md`).
   - The claims verifier recomputes only the "contradicted" half from the records. Even that needs an LLM extractor, which missed the "$340" statement (`results/2026-10-28-claims-check/Report.md`) and was wrong in 2 of 25 worked cases (`label_definition.md` Q4).
   - The materiality half has no source outside frontier models, which brings back the circularity and the unresolved terms-of-service question (`brief.md`).
   - WRIT-2K is probably filtered to clean runs ("no tool errors exist at all"), so natural contradictions may be rare.
   - Without idea 1's labels this fails. With them, it becomes idea 1's stage 2.

**Evidence against.** Even with data, a win may not be measurable here:
- Jev is already at 0.926 (`results/2026-11-18-rely1-m1/results/stock_models.json`).
- There are only 21 positives, and the pilot's Kev−Jev AUC CI was [−0.209, −0.034] (`results/2026-11-18-rely1-m1/results/kev_pilot.json`).

**Cheapest kill test ($0).** Bootstrap by task the AUC CI width that 21 positives allow against Jev's 0.926. If the half-width is above about 0.07, no Kev result on this evaluation set can show a win, and a larger person-labelled evaluation set has to come first.

---

## Idea 3. A learned model that checks the customer agreed to the call's actual arguments

The motivating cases are P045 and P097: the customer approved a round trip, the call books the outbound flight twice, and both labellers said "agreed".

1. **Extends our work: pass.** It builds on the agreement question and its labels.
2. **Fills a stated gap: pass.** A:B6-S6 §2 [F]: "the open problem is deciding whether it should have happened." A:B1-1 §6 [F]: 42 of 101 incorrect calls "break no compiled question, because the questions encode the policy rather than the user's request."
3. **Not a wrapper: FAILS.** A prompted step that extracts the agreed arguments and compares them with the call can be built in a week. The code-rule version was tightened three times and then dropped as a decider (`results/2026-11-18-rely1-m1/Report.md`). That is an engineering failure, not evidence of a learned capability.

**Also weak.** The frontier failure rests on 2 cases from an unreviewed model read (`results/2026-11-20-uncaught-38/Report.md`), and the rules block both of them.

**Cheapest kill test ($0).** Run Codex once in a subscription session on the 33 both-agreed uncaught actions, asking "list each argument of the call and the turn where the customer agreed to it". If it flags P045 and P097 without false flags on the 56 good actions, a prompt solves it.

---

## Idea 4. Detecting true-but-misleading statements (the certificate case, P112.S4)

1. **Extends our work: pass.** It builds on the definition (case 26) and the open items.
2. **Fills a stated gap: weak pass.** A:B1-4 §X [F]: "Human comprehension of faithfully rendered actions is the natural follow-up."
3. **Not a wrapper: pass.**
4. **Research core: pass, (a).** Both labellers answered "no" on P112.S4 (`results/2026-11-18-rely1-m1/results/provisional_checks.json`), and the rubric judge stopped it in only one of its two runs (`results/2026-11-20-uncaught-38/Report.md`).
5. **Data path: FAILS.**
   - There is 1 natural example.
   - The post says "no cheap way to find more" (`post.md`).
   - The pilot left these out because "writing them reliably needs more than a rewrite prompt" (`kev_pilot_plan.md`).
   - Model-written plants alone are explicitly not enough.

**Cheapest kill test ($0).** Use Codex to scan the 125 agreed actions for statements that are true and touch a condition the customer stated. If fewer than 10 plausible cases turn up, there is no dataset.

---

## Idea 5. A narrow question for skipped steps, plus the retail refund-method rule

1. **Extends our work: pass.** It builds on the open items and the 16 rules.
2. **Fills a stated gap: pass.** A:B7-S1 Limitations [F]: it "does not capture violation cases where a tool … should be invoked according to policy, but the agent chooses not to."
3. **Not a wrapper: FAILS.** Adding a question and a rule is exactly what the test excludes. Its expected effect is about 9 of 15 design-A misses (`brief.md`), all from one retail pattern on two orders (`results/2026-11-20-uncaught-38/Report.md`).

**Cheapest kill test.** Not needed as research. It is worth $0 as engineering before any held-out test.

---

## Non-research options (these do not count as survivors)

- **Run the sealed held-out test once,** scored against the good and bad rulings, before any further shaping.
- **Get the two review sheets answered.** This gives person labels and is the only way to weaken the circularity.
- **Write up the narrow-versus-broad comparison** as a measurement. Among the twelve papers read, none makes it (`prior_work.md`, "What this means").
- **Benchmark current agents** on public τ²-bench runs (`post.md` open items), and compare vendors' decision models on the two questions.
- **Approach a decision-model vendor or Sierra.** Not research, and judged here on no merits.

---

## Bottom line

Only idea 1 survives, and only if two things hold: the $5 replay test separates material contradictions from controls, and the person review sheets get answered so the measure can be validated. Even then, the main open question is whether simulator reliance means anything for real customers. If the replay test fails, nothing here clears the bar. The honest output is then the write-up plus the held-out test.

Sources from the web search:
- [Lost in Simulation, arXiv 2601.17087](https://arxiv.org/html/2601.17087v1)
- [UserProxyBench, arXiv 2609.38043](https://arxiv.org/pdf/2609.38043)
- [Same Failure, Different Cause, NeurIPS 2026](https://neurips.cc/virtual/2026/poster/169228)