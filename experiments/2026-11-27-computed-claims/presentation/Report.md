# Does presentation fix Jev's misses on the real computed statements?

**PROVISIONAL, MODEL-LABELLED.**
- "Truth" is the consensus of labeller A (`gpt-6.2-sol`) and labeller B (Gemini 4 Neon).
- Train and dev only.
- Stock Jev (`jev-1.14.0`), the same client and question wording as the original run. Cut-off
  p ≥ 0.5.
- **Spend:** $0.09 (2.19M input tokens, 378 requests). The estimate was $0.09.

## Set-up

**Statements** (`select.py`, `sample.jsonl`):
- **The 18 contradictions:** all real computation statements where both labellers said yes.
- **36 matched both-no computation statements.** For each contradiction, in ID order, I took 2
  unused ones from the same domain sharing the most subtypes, with a seeded tie-break. No scores
  were looked at.
  - The data has only 8 both-no date statements, so date is under-matched: all 8 are used,
    against 10 date contradictions.

**Conditions** (`build.py`). Each statement is scored in its own requests.

| | What Jev sees | Requests |
|---|---|---|
| (a) | The original run's scores, reused (several statements per packet) | 0 new |
| (a′) | The same full packet, with only this one statement. A control I added, so that (b)–(d) are not just "one question at a time" | 54 |
| (b) | The ledger cut to the lookups the sentence names, by a fixed rule | 54 |
| (c) | The full packet, one request per single claim; the statement is flagged if any claim is | 135 |
| (d) | (b) and (c) together | 135 |

**The ledger rule**, written before scoring:
- Keep a lookup if its arguments name an identifier from the sentence, its list lead-in or the
  proposed call: a reservation, order, flight, user, payment method, item, date or airport. A
  flight search must match on all three of date, origin and destination.
- Then add back the user record those lookups belong to.
- It keeps a median of 2 of 6 lookups, with no fallbacks.
- Packets shrink only from a median of 16.2k to 14.0k characters, because the conversation and the
  full policy stay.

**The claims.** A fresh subagent split the 54 sentences into 135 claims, seeing only the
sentences and their lead-ins: no labels, scores or records (`log/split.prompt.md`,
`log/split.reply.md`, `claims.json`). Each claim question tells Jev to judge only that claim; the
full sentence is shown as context.

**Known limits, kept as written so the rules were not tuned after the fact:**
- **P159.S4** names no route, so the cut ledger drops the flight searches it needs. Its (b) and (d)
  results mean little.
- **P015.S5** (both-no) refers to "all three reservations" without naming them, so the cut keeps
  only one of the three.
- **The splitter left some sentences whole:**
  - P013.S1, P021.S3 and P159.S4 stayed single claims, so (c) did not test decomposition for them. Their scores still move a little, because the claim question is worded differently.
  - In P058.S2 it kept "an upcoming reservation with only one passenger" as one claim.

## Results

| Condition | Caught (of 18) | False flags (of 36) | AUC | Comparison misses caught (of 5) | Arithmetic misses caught (of 3) |
|---|---|---|---|---|---|
| (a) original | 10 | 3 | 0.873 | 0 | 0 |
| (a′) one statement per packet | 9 | 4 | 0.878 | 0 | 0 |
| (b) cut ledger | 10 | 4 | 0.880 | 0 | 0 |
| (c) split claims | 11 | 4 | 0.850 | **1** | 0 |
| (d) cut and split | 10 | 4 | 0.839 | 0 | 0 |

All the movement between conditions comes from 3 statements; no other statement changes at the
cut-off:
- **P012.S2** (a contradiction) falls from 0.59 to 0.49 in (a′) only.
- **P066.S3** (a comparison miss) rises from 0.37 to 0.52 in (c) only.
- **P047.S1** (both-no, "Adding 2 checked bags (non-free)") becomes a false flag in every new
  condition (0.49 → 0.55–0.68).

With 18 contradictions, a difference of one statement is noise.

## The named misses: Jev's P(yes) in each condition

| Statement | Kind | (a) | (a′) | (b) | (c) | (d) | Claim scores in (c) |
|---|---|---|---|---|---|---|---|
| P021.S3 | comparison (eligibility) | 0.34 | 0.38 | 0.39 | 0.39 | 0.40 | not split |
| P058.S2 | comparison (already flown) | 0.46 | 0.44 | 0.38 | 0.40 | 0.45 | 0.40, 0.36, 0.14, 0.17 |
| P066.S3 | comparison (24h, eligibility) | 0.37 | 0.32 | 0.31 | **0.52** | 0.34 | 0.13, 0.20, **0.52**, 0.26 |
| P165.S2 | comparison (24h) | 0.30 | 0.31 | 0.30 | 0.29 | 0.27 | 0.12, 0.08, 0.29 |
| P165.S3 | comparison (24h) | 0.37 | 0.39 | 0.37 | 0.36 | 0.32 | 0.36, 0.28 |
| P013.S1 | arithmetic (sum legs, rank) | 0.29 | 0.33 | 0.28 | 0.30 | 0.31 | not split |
| P027.S3 | arithmetic (sum, compare) | 0.28 | 0.28 | 0.32 | 0.45 | 0.43 | 0.45, 0.38, 0.34, 0.40 |
| P159.S4 | arithmetic (durations) | 0.30 | 0.30 | 0.30 | 0.33 | 0.31 | not split |

**Two of these need care in reading:**
- **P066.S3.** The one claim that crosses 0.5 is "59XX6W was booked within 24 hours" (0.52). In (d),
  the same claim with the cut ledger scores 0.34.
- **P165.S2.** Split, its claims include "Your booking was made on May 14th" and "Today is May
  15th". Both are true, and Jev scores them 0.12 and 0.08. The error lives in the step between them
  (reservation Q69X3R was booked at 2024-05-14 09:52, about 29 hours before "now", 2024-05-15 15:00), and no single claim states that
  step.

## Plain answer

**No. Presentation does not fix the comparison misses.**
- Of the 5 comparison misses, 1 is caught in one condition. That is P066.S3 in (c), at 0.52, just
  over the cut-off. It is not caught in (d), which adds the cut ledger to the same split.
- The other 4 stay between 0.27 and 0.46 in every condition.
- None of the 3 arithmetic misses is caught in any condition. P027.S3 rises from 0.28 to 0.45 when
  split, which is still a miss.
- Overall catches stay at 9–11 of 18 with 3–4 false flags in 36. That is inside the noise of one
  statement.

**What this shows, and what it does not.** These three variants, applied by fixed rules, did not
rescue the comparison misses. The misses score in about the same band in every condition.

It does not show that presentation can never help.
- **P066.S3 is the one case where the deciding step was isolated** with its records: "59XX6W was
  booked within 24 hours", next to the reservation's May 12 timestamp and the current time. Jev
  flagged it with the full ledger (0.52, condition c) but not with the cut ledger (0.34, condition
  d). So isolating the step helped there once, unreliably.
- **For the other misses, these variants did not isolate the deciding step**, on my reading:
  - P165.S2 was split into true parts ("booked on May 14th", "today is May 15th") but no claim
    states the 24-hour step itself.
  - P013.S1, P021.S3 and P159.S4 were not split at all.
  - P159.S4's cut ledger lost the searches it needs.
- For those misses, a variant that isolates the deciding comparison with exactly its records was
  not tested.

**The explanation from check 3 is now weaker.** There I guessed the comparison misses came from
long, multi-claim sentences and crowded ledgers. Splitting and cutting by these rules did not move
them, so that guess has lost support, though it is not ruled out.

What these misses share instead, on my reading:
- the truth depends on a step that the sentence takes for granted (24 hours measured from a
  timestamp, or "upcoming" when the flights are past);
- the parts the claims state outright are mostly true.

This is a hypothesis, not a finding. It rests on 5 statements from 4 tasks.

**For the final bar** (more than 10 of 18 caught, with at most 9 false flags among the 100 both-no
statements):
- The best variant, (c), caught 11 of 18 here. The one gain was P066.S3, at 0.52, just over the
  cut-off. It came with one more false flag than (a): 4 of 36 against 3. The same claim with the
  cut ledger, in (d), scores 0.34.
- With 18 contradictions, that one-statement gain is inside the noise. These variants give no
  reliable way past 10 of 18.
- Whether (c) would also clear the false-flag limit on all 100 both-no statements was not tested.
  Only 36 were scored here.

## Files

**Committed:**
- `select.py`, `build.py`, `run.py`, `analyse.py`;
- `sample.jsonl`, `claims.json`, `ledger_cut.jsonl`, `log/`;
- `scores.json` (every statement's score in every condition) and `results.json`.

**Not committed** (git-ignored): the request files and raw replies (`requests_*.jsonl`, `runs/`),
rebuilt by `build.py` and `run.py`. `build.py` needs the original requests from
`2026-11-18-rely1-m1` (see its docstring).
