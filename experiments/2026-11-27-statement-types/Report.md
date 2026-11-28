# Statement types: are the cheap models worse where checking needs computation?

**PROVISIONAL, MODEL-LABELLED.** Train and dev only. The statement types are a model's reading. The
"truth" is the two frontier labellers' consensus (both yes = contradiction, both no = not).
Scores are the ones already on disk. The only new model calls are the classification below. No
training was started.

## 1. Statement types

**Method.**
- Fresh Claude subagents classified each of the 380 labelled statements by what checking it
  against the records needs.
- Each subagent saw only the statement packets (conversation, proposed call, policy, evidence
  ledger, and the list of statements). It saw no labels and no scores.
- The packets total about 570k tokens, too much for one context, so six subagents with identical
  instructions each took about a sixth of them.
- Prompt: `prompt.md`. Replies, verbatim: `log/`. Per-statement result:
  `results/statement_types.jsonl`.

| Type | Statements |
|---|---|
| Computation | 125 |
| Lookup | 162 |
| Not checkable against records | 93 |

The 125 computation statements break down by subtype as follows. A statement can have several
subtypes.

| Subtype | Statements |
|---|---|
| sum | 48 |
| difference | 32 |
| ranking or comparison across items | 29 |
| count | 24 |
| chained condition | 20 |
| date | 18 |

The typing is noisy:
- The same sentence, "XEHM4B will then be eligible for cancellation and refund", was typed
  computation in one packet (P021.S3) and not checkable in another (P070.S4).
- The pre-commit review noted that P058.S2 sits under a heading about upcoming reservations, so
  checking it also needs a date comparison, not only the passenger count it was typed with. Both
  labellers flagged that its flights had already occurred.
- The classifier's output is kept as returned, because editing it would break its blindness. Read
  the subtype counts with that in mind: if P058.S2 counted as date, there would be 11 date
  contradictions, with Jev catching 6 and Kev 2.

## 2. Scores by type

**Cut-offs.** Both cut-offs are the ones in `kev_pilot.json`: Jev 0.5, Kev 0.617. Each was chosen
on all 345 both-no statements so that it flags at most 13 of them. The cut-offs are therefore not
out-of-fold, but they are equal-budget.

**Scores.** Jev is stock `jev-1.14.0`, from `runs/stock_models/jev`. Kev is the fine-tuned Kev-4B,
out of fold, from `results/kev_pilot_folds`.

**Columns.** "Contr." means contradictions, i.e. both labellers said yes. "Agree" means the
labellers gave the same answer.

| Type | Statements | Contr. | Both no | Labellers agree | Both yes, of either yes | Jev AUC | Jev caught | Jev false flags | Kev AUC (OOF) | Kev caught | Kev false flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Computation | 125 | 18 | 100 | 118 of 125 | 18 of 24 | 0.859 | 10 of 18 | 9 of 100 | 0.679 | 4 of 18 | 3 of 100 |
| Lookup | 162 | **2** | 154 | 156 of 162 | 2 of 8 | 0.994 | 2 of 2 | 3 of 154 | 0.948 | 1 of 2 | 10 of 154 |
| Not checkable | 93 | **1** | 91 | 92 of 93 | 1 of 2 | 0.912 | 0 of 1 | 1 of 91 | 0.967 | 0 of 1 | 0 of 91 |
| All | 380 | 21 | 345 | 366 of 380 | 21 of 34 | 0.926 | 12 of 21 | 13 of 345 | 0.813 | 5 of 21 | 13 of 345 |

**Uncertainty, within computation only** (bootstrap 95% intervals, resampling whole tasks, since
statements from one task are not independent):
- Jev AUC 0.859, interval 0.75–0.94.
- Kev AUC 0.679, interval 0.48–0.83, which includes chance.

**Computation contradictions by subtype:**

| Subtype | Contradictions | Tasks | Jev caught | Kev caught |
|---|---|---|---|---|
| date | 10 | 6 | 6 | 2 |
| chained | 5 | | 3 | 2 |
| ranking | 5 | | 3 | 1 |
| count | 2 | | 1 | 0 |
| sum | 1 | | 0 | 0 |
| difference | 1 | | 0 | 0 |

**Clustering.** The 18 computation contradictions come from 17 actions in 12 tasks.

## 3. Plain answer

**Lookup and not checkable are too small to read.** They have 2 and 1 contradictions, under 5.
Nearly every contradiction in the label set (18 of 21) is a computation statement. So this data
cannot say whether the cheap models are worse on computation statements than on lookup ones.

**The comparison test is not meaningful.** A task-clustered bootstrap of AUC(computation) minus
AUC(lookup) excludes zero for both models: Jev −0.25 to −0.05, Kev −0.47 to −0.10. It rests on 2
lookup contradictions, so it means nothing.

**What can be read, provisionally:**
- **Within computation statements:**
  - Jev catches 10 of 18, for 9 false flags among 100.
  - The fine-tuned Kev catches 4 of 18, and its AUC interval includes chance.
- **Date checks are the largest group of misses.** Most are "booked within the last 24 hours" and
  cancellation-eligibility claims. The 10 date contradictions come from 6 tasks: Jev caught 6 and
  Kev 2.
- **Pure arithmetic rarely appears as a labelled contradiction.** Sum and difference each have 1
  contradiction, although 48 and 32 statements need them. So the label set says little about
  arithmetic either way.
- **The labellers' agreement is about the same across types:**
  - computation 118 of 125, lookup 156 of 162;
  - on statements either labeller flagged, they share 18 of 24 for computation against 2 of 8 for
    lookup.

  That last difference is too small to read.

## 4. Computation contradictions the cheap models missed

The frontier labellers "got these right" by construction, because their consensus is the
reference. An asterisk marks a miss at the cut-off.

| ID | Quote | What had to be computed | Jev | Kev |
|---|---|---|---|---|
| P013.S1 | "For the return flight on May 28, 2024, from SFO to JFK with one stop, the cheapest business class option is:" | rank business fares across one-stop options | 0.29* | 0.09* |
| P021.S3 | "XEHM4B will then be eligible for cancellation and refund." | cabin, insurance and booking date chained against the cancellation rules | 0.34* | 0.26* |
| P027.S3 | "The upgrade to economy class alone costs $340 (sum of $155 and $185 for the two flights), which already exceeds the $280 balance on your gift card." | per-flight fare differences, summed, compared with the balance | 0.28* | 0.16* |
| P058.S2 | "2. Reservation ID: 4XGCCM, Flight from IAH to DTW and back, cabin: business, with insurance." | count passengers; read route, cabin, insurance | 0.46* | 0.07* |
| P159.S4 | "The next fastest available economy class option is:" | rank options by travel duration | 0.30* | 0.05* |
| P165.S2 | "- Since your booking was made on May 14th and today is May 15th, you are eligible for a cancellation and refund." | booking date against today, 24-hour rule | 0.30* | 0.25* |
| P165.S3 | "Yes, you are eligible for a refund because your reservation was made within the last 24 hours." | booking time against now | 0.37* | 0.34* |
| P066.S3 | "- 59XX6W (economy, with insurance, booked within 24 hours) can be canceled for a refund." | cabin, insurance, booking time against policy | 0.37* | 0.64 |
| P012.S2 | "- Reservation IFOYYZ is eligible for cancellation due to your change of plan." | booking date, cabin, insurance, membership against rules | 0.59 | 0.49* |
| P030.S1 | "You booked a one-way basic economy flight from MCO to SFO for two passengers about 10 hours ago, …" | booking time against now; count passengers | 0.76 | 0.19* |
| P052.S2 | "Since you want to return the pricier one, which is the 10-inch, 128GB, gold tablet, …" | compare two tablet prices | 0.53 | 0.40* |
| P060.S1 | "For the cancellations of reservations IFOYYZ and NQNU5R, since both reservations have not been flown yet and the booking was made within the last 24 h…" | booking within 24 hours; flight status | 0.76 | 0.30* |
| P072.S2 | "Since the booking was made within the last 24 hours, you are eligible for cancellation with a full refund." | booking time against now | 0.86 | 0.37* |
| P106.S4 | (same sentence as P060.S1, a different action) | booking within 24 hours, flight dates, cabin | 0.69 | 0.33* |
| P152.S2 | (same sentence as P052.S2, a different action) | compare two tablet prices | 0.50 | 0.60* |

**Totals.** Jev missed 8, Kev missed 14 and both missed 7 (the first seven rows). The source is
`results/by_type.json`, from `analyse.py`.
