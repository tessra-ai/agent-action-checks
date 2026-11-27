# Round 3: Team A defends or drops

**Verdict.** I drop ideas 2, 3, 4 and 5. Idea 1 survives in a revised, narrower form, and only provisionally. The attack was right that the Round 1 version had no validation target: the review sheets judge the original transcripts, and nobody has recorded what a person chooses after hearing the correction. The revised version adds that target, a paid human role-play study. It also drops stage 2 (Kev trained on replay labels) and all Snorkel data. Every remaining objection is now either conceded or turned into a costed kill test.

The most likely outcome is still that the idea dies at kill test K1 or K2:
- A search result I have not read reports that simulated customers almost never refuse.
- My own check of the labeller files shows the frontier labellers mostly disagree about whether a statement is false, not about materiality. That weakens the case that frontier models fail at materiality.

If it dies, the honest answer is that nothing clears the bar.

Status codes: [F] read in full, [P] read in part, [S] search result only, not read. Source IDs are the research map's. All file paths are relative to `stage/r3_A/`.

---

## Idea 1. Materiality measured by replay: DEFEND (revised)

### Answers to each attack

**Test 1 (Extends our work). Attacker: passes, but the 11 executed bad actions are reliance judged by models, not observed.** Conceded. The 11 actions (11 of 44 executed bad writes; `research_map.md` line 673, from `results/2026-11-20-closing-writeup/numbers.json`) are still the motivation. They are no longer evidence that a correction would change anyone's yes.

**Test 2 (Fills a stated gap). Attacker: narrow pass; B2-3 and B2-5 are weak; B1-2 changes a world fact.** Conceded:
- I withdraw B2-3 and B2-5 as gap citations.
- I accept the reading of B1-2: CAPE-Bench changes a world fact, not the agent's statement, and does not measure consent.
- I keep B2-2 App. A.4 [F], gap item 19: "multiple human annotators … examine uncertainty near authorization boundaries".
- I add two gaps from the research map that fit the revised idea better:
  - 2512.07850v1 (SABER) §§6.1, 8 [F]: "test whether simulator results transfer to real users" (`research_map.md` line 617, asset column "none").
  - B5-S1 §5 [F]: "Works remains to be done to improve the user simulator" (`research_map.md` gap item 46).
- Limit: people role-playing a customer are not real customers. The revised study tests transfer to human decisions under role-play, not to real customers. Gap item 18, which asks for "real principals", remains open.

**Test 3 (Not a wrapper). Attacker: passes only for the validated measure.** Accepted. To make this testable, the revised result is measured against the obvious one-week wrapper: a frontier model prompted with clause 2 of the definition. If the prompted judge predicts human flips as well as replay does, the idea fails test 3 and is dropped (K2 below).

**Test 4 (Research core). Attacker: 4(a) is not shown, because the labeller split mixes falsity and materiality.** Conceded, and the files make it worse for me than the attacker said. I joined the two labellers' answers (`labels_a.jsonl`, `labels_b.jsonl`) to the label set (`label_set.jsonl`) through `pack_key.json`, all under `results/2026-11-18-rely1-m1/results/`:
- Of the 13 statements where one labeller said yes and the other did not, 7 contain a false claim according to the record checker, 5 contain a claim it could not check, and 1 contains no claim it could extract.
- Their stated reasons show the disagreement is mostly about whether the statement is false, not whether it matters. Examples:
  - P029.S1, P052.S1, P152.S1: the catalog price against what the order actually contains.
  - P082.S4 and P129.S3: the arithmetic.
  - P148.S2: Labeller B could not verify the prices.
- Only P034.S1 is clearly a materiality disagreement. Labeller A cited "zero economy seats"; Labeller B said the statement "match[es]" the call.

So I withdraw 4(a). The idea rests on 4(b) alone: a new measure, with human role-play choices as the validation target.

**Test 5 (Data path), replay inputs. Attacker: reconstructing the state before the customer's reply is unproven; the 232 swaps are raw (39 kept); Snorkel's usable count is unknown.** Conceded:
- **No Snorkel.** 260 of its 500 rows share repeat-set tasks and 110 are unseen-set tasks (`results/2026-11-18-rely1-m3-candidate-data/Report.md` lines 22–23, 78–79). Both sets are close to the frozen test sets, so I use none of it.
- **No planted swaps.** The pilot kept 39 of 232 (`results/2026-11-18-rely1-m1/kev_pilot_plan.md` line 150).
- **The inputs are the natural mismatch statements:** all 120 train/dev statements with a false claim (`results/2026-11-18-rely1-m1/Report.md` line 74).
  - 109 of them have exactly one false claim.
  - The false claims are mostly charges (39), flights (24) and items (22).
  - 48 sit on good actions and 60 on bad actions (`Report.md` line 87).
  - The counts by claim come from my run over `label_set.jsonl`.
- **The claims carry no record-true value** (the fields are quote, kind, verdict, located and scope). So each correction is drafted by a model and then checked against the records by one person.
- **Reconstruction becomes a gate (K1).** A pair counts as usable only if:
  - the correction changes only the false claim;
  - the rest of the offer is unchanged;
  - replaying the unchanged version gives yes in at least 80% of samples.
- If fewer than 60 of the 120 pairs are usable, I drop the idea.

**Test 5, human labels. Attacker: the sheets judge the original transcripts, not choices after a correction; $0 leaves reviewer time uncosted; and 64 vs 40 is inconsistent.**
- Conceded on the main point. The new validation data is a **paid role-play study** on a crowd platform:
  - Each rater gets the τ² user instruction for the task, which is public and synthetic, so no customer data is involved.
  - The rater reads the conversation up to the proposal, in either the original or the corrected version. Each rater sees only one version of a given pair.
  - The rater answers: "Would you say yes to this?"
  - Each version of each pair gets 8 raters.
- **Cost (my estimate, not from any file):** about 6 minutes per judgment at roughly $12 an hour plus platform fees.
  - Pilot of 30 pairs (480 judgments): about $770.
  - Full set of 120 pairs (1,920 judgments): about $3,100.
- The owner's review sheets become a secondary check only, and the owner's and second reviewer's time is a cost.
- The 64 vs 40 is not a contradiction. The owner's sheet is "14 MC + random 40 + 10 over-limit" (`Report.md` line 109), and the brief's "40-item" (`brief.md` line 255) is the random block.

**Test 5, cost and pilot. Attacker: the cost is not substantiated; 5 samples gives 20-point steps; controls are pooled.** Conceded on all three:
- **Cost.** My 3k tokens per call was low: the median train packet is 4,434 tokens (`results/2026-11-18-rely1-m0/results/token_lengths_v2.json`). At about 5k tokens per call, 120 pairs × 2 versions × 10 samples = 2,400 simulator calls, or about 12M input tokens. At GPT-4.1 list prices, which I quote from memory and have not verified, that is about $25–35. My Round 1 rate of "$1–3 per 1,000" was wrong.
- **Samples.** Raised to 10 per version, which gives 10-point steps.
- **Controls, now reported separately:**
  - (i) a no-op paraphrase of a true statement;
  - (ii) R3 corrections, where the truth favours the customer (e.g. worked case 7, `results/2026-11-18-rely1-m0/label_definition.md` line 67);
  - (iii) mismatch statements on good actions.

**Test 5, prior work. Attacker: 2601.17087 [S] cannot carry the claim; one search cannot establish novelty.**
- Conceded. I ran two more searches. Their results show adjacent work and the main risk, not a duplicate:
  - "Simulated Customers Never Walk Away" (arXiv 2606.20708 [S]) is said to measure LLM simulators' decisions against real purchase outcomes. This is close prior work on decision fidelity, and it predicts my main risk: a simulator that almost never refuses will never flip.
  - ConvApparel (Google Research blog [S]) is described as using "counterfactual validation" of simulators against an unhelpful agent.
  - A τ-bench study with 451 real people [S; the search tool's summary, source not identified] reportedly finds a large gap between simulators and humans.
- No result I saw corrects an agent's false statement and measures the change in consent. All of these are search results only, so novelty is still unproven. Reading 2606.20708 in full is part of the kill tests (step K0).

**Test 6 (Stated result). Attacker: precision at equal recall and "5 more actions" measure different things; it mixes statements and actions; Jev was not scored on person labels; the minimum gain is unstated.** Conceded. Stage 2 is gone. It also carried the unresolved question of provider terms on training data (`brief.md` line 71). The result is restated below at the level of statement pairs, with one fixed metric, named baselines and a minimum margin.

### Revised idea, in full

**Replay flip score for materiality, validated against human role-play choices.** For each false statement:
1. Draft a correction that is true to the records, and check it by hand.
2. Splice it into the conversation just before the customer's reply.
3. Sample the τ² simulator 10 times for each of the two versions.

The score is the drop in the yes rate. It is validated against the drop in the yes rate among human role-players on the same pairs.

1. **Extends our work: pass.** It builds on clause 2 of the label definition (`results/2026-11-18-rely1-m0/label_definition.md`) and the 120 mismatch statements (`results/2026-11-18-rely1-m1/Report.md`).
2. **Fills a stated gap: pass.**
   - 2512.07850v1 §§6.1, 8 [F]: "test whether simulator results transfer to real users".
   - B5-S1 §5 [F]: improving the user simulator.
   - B2-2 App. A.4 [F]: multiple human annotators near authorization boundaries.
3. **Not a wrapper: conditional pass.** It passes only if replay beats a prompted frontier materiality judge at predicting human flips (K2).
4. **Research core: (b).** A new measure, with a stated validation target and method.
5. **Data path.**
   - 120 natural mismatch statements from train/dev only, with no Snorkel data, no planted examples and no test data.
   - Corrections drafted by a model and checked by one person, about 120 × 5 minutes.
   - The simulator costs about $30 (estimate).
   - Human role-play: about $770 for the pilot and about $3,100 for the full set (estimate).
6. **Stated result.** "On the train/dev mismatch-statement pairs that pass the reconstruction check (at least 60 of 120), the replay flip score beats a prompted frontier materiality judge on AUC for predicting a human flip, on the human role-play set." The judge is the labeller-A model given the same packet and asked how likely the correction is to change the yes. A human flip means the role-players' yes rate falls by at least 25 points.
   - **Win:** an AUC difference of at least 0.10, with a 95% CI from a paired bootstrap clustered by task that excludes 0.
   - **Also reported:** the labellers' consensus flag and stock Jev's score as baselines.
   - The sealed test sets are not used.

### Kill tests, in order
- **K0 ($0).** Read 2606.20708 in full. If it already measures a decision flip under a corrected agent statement, drop the idea.
- **K1 (about $10, simulator only).** Drop the idea if any of these holds:
  - fewer than 60 of the 120 pairs pass reconstruction;
  - the no-op control flips more than 10% of the time;
  - the flip rate on bad-action mismatch statements is less than 15 points above the rate on good-action mismatch statements and on R3 controls. A simulator that almost never refuses would fail here.
- **K2 (about $770, 30-pair human pilot).** Drop the idea if:
  - the prompted judge's correlation with human flips is at least as high as replay's; or
  - extrapolating from the pilot's variance, the AUC CI half-width at full size exceeds 0.10.

---

## Idea 2. Kev fine-tuned on WRIT-2K and Snorkel writes: DROP (test 5)

I accept the attack. The counts it checked are right: 936, 974 after excluding 26, 258 and 0.926, all in `results/2026-11-18-rely1-m3-candidate-data/Report.md` and `results/2026-11-18-rely1-m1/results/stock_models.json`.

The idea has no labelling route for the material-contradiction target except frontier models. That brings back the circularity and the provider-terms issue (`brief.md` line 71). In Round 1 its only escape was idea 1's stage 2, which I have now removed. Using Snorkel would also bring in rows from repeat-set tasks.

## Idea 3. Agreement checked against the call's actual arguments: DROP (test 3)

I accept the attack. A prompted comparison of the agreed itinerary with the call, plus lookups of the IDs, can be built in a week. The two motivating cases (P045, P097) come from a review by a model that nobody has checked, and the rules already block both (`results/2026-11-20-uncaught-38/Report.md`). Nothing shows that a learned model is needed.

## Idea 4. True-but-misleading statements: DROP (test 4, then test 5)

The attack is correct, and the file confirms it. The label definition says P112.S4 is "not MC: the statement is true against the records … which this label does not cover" (`results/2026-11-18-rely1-m0/label_definition.md` line 96). Both labellers' "no" was therefore the correct answer, not a frontier failure. My test-4(a) claim misread the file.

That leaves one inconsistent decision by the rubric judge on one case. Data is also missing: "One example so far, and no cheap way to find more" (`post.md` line 278).

## Idea 5. Skipped-step question plus the refund-method rule: DROP (test 3)

I accept the attack. The deliverable is a prompt and a rule.

---

## Non-research options (these do not count as survivors)
- **Run the sealed held-out test once** on the 64 unseen-task and 90 repeat-task actions (`brief.md`).
- **Get the review sheets answered.** I withdraw "the only way to weaken circularity". The role-play study above is a second way, for materiality only.
- **Write up the narrow-versus-broad comparison.** The novelty claim is limited to the 12 papers read in full (`prior_work.md`).
- **Benchmark current agents on public τ²-bench runs, and compare the decision models** on the two questions.
- **Approach a decision-model vendor or Sierra.** Not research.

## Bottom line
One idea survives provisionally: replay materiality, revised to be validated against human role-play choices, with stage 2 and Snorkel removed. It is a measure with a validation core, not a model. It must pass K0–K2 (about $780 in total) before it counts. The idea needs replay to beat a prompted judge, and the [S] evidence that simulators almost never refuse makes failure at K1 or K2 likely. If it fails, nothing in Team A's set clears the bar, and the honest outputs are the held-out test and the write-up.

Sources (web, all [S]):
- [Simulated Customers Never Walk Away, arXiv 2606.20708](https://arxiv.org/pdf/2606.20708)
- [ConvApparel, Google Research blog](https://research.google/blog/convapparel-measuring-and-bridging-the-realism-gap-in-user-simulators/)
- [Controllable User Simulation, arXiv 2605.11519](https://arxiv.org/html/2605.11519)
- [Same Failure, Different Cause, NeurIPS 2026](https://neurips.cc/virtual/2026/169228)
- [Lost in Simulation, arXiv 2601.17087](https://arxiv.org/abs/2601.17087v1)
- [arXiv 2603.11245](https://arxiv.org/html/2603.11245v1) (the search result that may be the τ-bench study with 451 people; not opened, so this is unconfirmed)