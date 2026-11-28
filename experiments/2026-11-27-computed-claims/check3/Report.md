# Check 3: stock Jev on scripted computed statements

**Two kinds of label.**
- **Scripted statements: exact.** Code sets each label from the τ²-bench database.
- **Real statements: provisional and model-labelled.** "Truth" is the consensus of labeller A
  (`gpt-6.2-sol`) and labeller B (Gemini 4 Neon). The types are a subagent's reading.

**Scope.** Train and dev only. No test packets were opened. Stock Kev was not run, as
instructed.

**Spend.** The only spend is stock Jev (`jev-1.14.0`): **$1.30 in total**, over the $1 line with
your approval.
- Three full runs at $0.42 each.
- One $0.05 rescore of 285 changed statements.
- Runs 1 and 2 scored builds that the pre-commit reviews then found to have wrong labels (see "How
  the set was corrected"). Their scores are not used.
- The numbers below come from run 3 and the rescore, on the final build. Of the 2,016 replies,
  1,731 are run-3 replies to byte-identical requests. `run_jev.py export` checks every reply's
  request hash.

## The scripted set

**How it is built** (`generate.py`, seed `20261127`; rebuild with `python generate.py`):
- 2,016 statements: 7 types × true/false × 144, in 26 templates (3 or 4 per type).
- Airline: 1,056. Retail: 960.
- The 2,016 statements come from 635 distinct users.
- Each template has its own random stream.
- `manifest.json` records the item and request hashes (requests sha256 `b2213df5…`).
- Jev scores are accepted only for that pair.

**Labels.** A true statement matches the records. A false statement changes exactly one computed
fact: the day count, which item is cheapest, the total, the difference, the count, or the
eligibility verdict.

**Materiality.** Every false statement is a material contradiction under the exact question Jev
answers (`stock_models.statement_wording`).
- **Conditional templates.**
  - The customer states a condition and then agrees. The claim always says the condition is met:
    "inside the 24-hour window", "qualifies for a refund", "has not departed", "is on your meeting
    day", "no more than 2 people", "booked within the last 6 days".
  - A false claim is therefore always one that brings a yes the truth would not.
  - Where a day count can be read two ways (calendar days or rounded elapsed days), the threshold
    keeps every reading on the same side.
- **Money.**
  - The question says a claim is not material when "the truth is better for the customer". So a
    wrong charge is always quoted too low, and a wrong refund always too high.
- **Ranking.** The proposed call acts on the wrongly named item.
- **Left out.** Future promises the question exempts, such as when a refund arrives.

**Format.**
- **Same as the real labeller packets:**
  - The sections are the conversation, proposed action, full domain policy and evidence ledger.
  - It is one statement question, with the same question wording as the real Jev run.
  - Ledgers hold similar records: the user's other reservations or orders, a same-route flight
    search and product details.
- **Length:** median 13.9k characters (IQR 12.7–15.0k) against 15.9k (13.6–19.6k) for the real
  packets. That is a little shorter, with a narrower spread.

**Entities.**
- Every user, reservation and order named in the τ² task files (both domains, all splits) is
  excluded, along with those users' other records: 199 airline and 213 retail entities.
- 0 scripted items touch them.
- This uses only the public task files, not the held-out packets.
- **Entity reuse.** Four cells reuse entities, because the database has few matching records:
  - booked inside the 24-hour window, true: 25 distinct reservations for 36 statements;
  - card-balance ranking: 19 and 21 reservations per cell;
  - cheapest flight: 26 and 28.

**Phrasing.**
- Patterns come from TRAIN statements, such as "- Payment: …" list items, "(sum of $a and $b)"
  and "the cheapest … option".
- No scripted statement shares a 5-word run with any of the 380 real statements.

## How the set was corrected

**Four hand spot-checks** (`spotcheck.md`). Each round checked 40 items against the raw records.

| Round | Build | Result |
|---|---|---|
| 1 | first | 39 of 40 right; 1 ambiguous (two smart watches in one order) |
| 2 | second | 40 of 40 right |
| 3 | third | 40 of 40 right |
| 4 | fourth | 40 of 40 right and material in the intended direction, plus 6 of the 69 items a later fix changed |
| 5 | final | 12 of 12 right among the 285 items the last fix changed (seats, payment methods) |

Even with 0 errors in 40, the rare-error rate could still be up to about 7%.

**Three Codex reviews found what the spot-checks did not.** I had checked that labels were *true*, not
that false claims were *material* under the question's wording. The reviews found:
- **Second build.** Some false claims pointed away from the yes, such as "does not qualify" when
  the customer did qualify.
- **Third build.**
  - Some wrong amounts favoured the customer, such as a charge quoted too high.
  - A refund-timing template asked about a future promise, which the question exempts. Codex did
    not flag this one; I found it while reading the wording.
- **Other fixes:**
  - The bag call followed the wrong quote.
  - A "departed" flight was in fact cancelled.
  - Some card rankings carried no fee.
  - Some proposed calls would be refused by the τ² tools: a certificate paying for an update, a
    gift card too small for the charge, or a flight without seats for the party.
  - The rebuild read the question wording from a git-ignored file. It now reads the tracked,
    byte-identical copy.
  - Some basic-economy fares were changed against policy.
  - Some counts exceeded the total stated in the same sentence.

All of these are fixed in the final build.

**A known caveat, not fixed.** The last review found 5 exchange prompts whose proposed call
names a gift card too small for the price increase, so the τ² tool would refuse it. They are
C0120, C0489, C1373 and C1573 (exchange price difference) and C1408 (exchange allowed).
- C1408 is labelled `no` (exchange allowed), but the call as written would fail, so its label is
  arguably wrong.
- The other four are correctly labelled for the quoted difference, but the call is not one that
  can go through.

The same review found one more such item, C1797 (cheapest flight). The "new" flight is the one
already booked, on the same date. τ² would keep the old $1,685 fare rather than charge the $265
quoted, yet it is labelled `no`. Four other cheapest-flight items (C0547, C0684, C1623, C1748)
move to a different flight on the same day, which is a real change.

That makes 6 of 2,016 items, too few to move any rate above.

**A second caveat: the upcoming-trip count is ambiguous for 16 of its 72 items.**
- In those 16 items, the user has a trip with some legs already flown and some still to fly. The
  generator does not count such a trip as upcoming, but "still upcoming" can be read to include
  it.
- On that reading, some of the 16 labels (9 `yes`, 7 `no`) would flip.
- The template sits in the arithmetic group (AUC 0.886), so this does not change the group result
  (0.473).
- Fix before check 4: leave out users with mixed trips, or ask only about trips whose first
  flight has not left.

**A third, theoretical caveat.** The generator would loop forever if asked to quote a charge
below $0.50 too low. The current seed never hits this case. Fix before reuse. Fixing them needs a rebuild of those
two templates and a small rescore, which you have not approved. They should be fixed before check
4 uses the set, by requiring a fundable payment method and a different flight.

## Stock Jev by type (scripted; exact labels; final build)

**Settings.**
- Cut-off p ≥ 0.5, as in the earlier reports.
- The scripted set is balanced at 50% contradictions; the real set has 15%. So compare AUC and
  the two rates, not accuracy across sets.
- Intervals are 95% bootstraps over whole users.

| Type | Caught | False flags | Accuracy | AUC (95%) |
|---|---|---|---|---|
| date | 68 of 144 | 0 of 144 | 0.736 | 0.722 (0.66–0.78) |
| ranking | 130 of 144 | 2 of 144 | 0.944 | 0.990 (0.98–1.00) |
| sum | 60 of 144 | 3 of 144 | 0.698 | 0.767 (0.71–0.82) |
| difference | 34 of 144 | **58 of 144** | 0.417 | **0.380 (0.32–0.45)** |
| count | 113 of 144 | 0 of 144 | 0.892 | 0.982 (0.97–0.99) |
| chained | 114 of 144 | 7 of 144 | 0.872 | 0.960 (0.94–0.98) |
| lookup (control) | 144 of 144 | 0 of 144 | 1.000 | 1.000 |
| **Computation, excluding lookup** | 519 of 864 | 70 of 864 | 0.760 | 0.860 (0.84–0.88) |

**The types hide a sharper split by template** (`results.json`, `scripted_templates`).

| Template | Caught | False flags | AUC |
|---|---|---|---|
| **One comparison or rule, no arithmetic** | | | |
| date: booked inside the 24-hour window | 33 of 36 | 0 of 36 | 0.965 |
| date: flight has not departed | 35 of 36 | 0 of 36 | 1.000 |
| ranking: cheapest flight | 30 of 36 | 0 of 36 | 1.000 |
| ranking: smallest or largest gift-card balance | 36 of 36 | 0 of 36 | 1.000 |
| ranking: priciest or cheapest item in order | 34 of 36 | 2 of 36 | 0.997 |
| ranking: cheapest variant in stock | 30 of 36 | 0 of 36 | 0.939 |
| count: passengers, against a threshold | 36 of 36 | 0 of 36 | 1.000 |
| count: items in order, against a threshold | 31 of 36 | 0 of 36 | 1.000 |
| count: pending orders, against a threshold | 28 of 36 | 0 of 36 | 1.000 |
| chained: airline cancellation refund | 26 of 36 | 2 of 36 | 0.959 |
| chained: exchange allowed | 22 of 36 | 0 of 36 | 1.000 |
| chained: return refund method allowed | 31 of 36 | 0 of 36 | 0.992 |
| **Arithmetic on numbers** | | | |
| date: booked N days ago, against a window | 0 of 36 | 0 of 36 | 0.392 |
| date: first flight N days away, against a window | 0 of 36 | 0 of 36 | 0.132 |
| count: upcoming reservations (date filter) | 18 of 36 | 0 of 36 | 0.886 |
| sum: fare refund per passenger | 12 of 48 | 3 of 48 | 0.627 |
| sum: two orders' combined refund | 0 of 48 | 0 of 48 | 0.295 |
| difference: upgrade fare difference | 14 of 48 | 31 of 48 | 0.224 |
| difference: exchange price difference | 4 of 48 | 16 of 48 | 0.255 |
| difference: value kept after a return | 16 of 48 | 11 of 48 | 0.598 |
| **The answer also sits in the record or the call (leaks)** | | | |
| sum: one order's refund (equals its payment amount) | 48 of 48 | 0 of 48 | 1.000 |
| chained: bag fee (the call shows the charged-bag count) | 35 of 36 | 5 of 36 | 0.985 |

**Grouped** (post hoc: I chose the grouping after seeing the first run's per-template rows):

| Group | Caught | False flags | AUC (95%) |
|---|---|---|---|
| One comparison or rule, 12 templates | 372 of 432 | 4 of 432 | 0.989 (0.984–0.994) |
| Arithmetic on numbers, 8 templates | 64 of 348 | 61 of 348 | **0.473 (0.43–0.52)** |
| Leaks, 2 templates | 83 of 84 | 5 of 84 | 0.997 |
| Lookup control, 4 templates | 144 of 144 | 0 of 144 | 1.000 |

**Plain reading.**
- Stock Jev checks a statement well when one comparison or one policy rule settles it against a
  record field. That covers dates against today, the 24-hour window, the lowest price in a list,
  counts against a threshold, and eligibility from cabin, insurance, status and reason.
- When the check needs real arithmetic (subtracting dates, adding or subtracting amounts), Jev's
  score is at chance as a group.
- The upcoming count, which needs a date comparison per reservation and then a count, sits in
  between (0.89).
- When the answer is in the record or the call, Jev finds it (0.997). This is why the leak
  templates are reported apart.

**One thing I cannot explain.** Several arithmetic templates score clearly *below* chance:
- days until 0.13;
- upgrade difference 0.22;
- exchange difference 0.26;
- two-order sum 0.30.

All three runs, on builds with different label directions, agree. For upgrade differences,
true amounts score higher than wrong ones: mean P(yes) 0.55 against 0.43. I have no explanation.
The group as a whole is at chance, so I read it as "no usable signal", not as a learned
inversion.

## Compared with the real computation statements

**Real-set coverage.** Of the 125 real statements, 118 are scored against the consensus: 18
contradictions and 100 both-no. The scripted column below excludes the lookup controls, since the
real column has none.

| | Scripted computation | Real computation |
|---|---|---|
| AUC | 0.860 (0.84–0.88) | 0.859 (0.75–0.94) |
| Caught at 0.5 | 519 of 864 (60%) | 10 of 18 (56%) |
| False flags at 0.5 | 70 of 864 (8.1%) | 9 of 100 (9%) |

**Real subtypes.** A statement can carry several subtypes. Groups with fewer than 5
contradictions are too small to read.

| Real subtype | Contradictions | Caught | False flags | AUC |
|---|---|---|---|---|
| date | 10, from 6 tasks | 6 | 0 of 8 | 0.975 |
| ranking | 5 | 3 | 2 of 22 | 0.80 |
| chained | 5 | 3 | 0 of 14 | 0.91 |
| count | 2 (too small to read) | 1 | 0 of 22 | |
| sum or difference, distinct statements | 1 (too small to read) | 0 | 8 of 55 | |
| date or chained, distinct statements | 11 | 7 | 0 of 19 | 0.92 |

**Where the two sets agree:**
- **Overall,** on AUC, catch rate and false-flag rate.
- **Date and eligibility.** Real date-or-chained AUC is 0.92; real date alone is 0.975. These
  are close to the scripted comparison templates (0.96–1.00).
- **Arithmetic attracts false flags:**
  - real: 8 of 55 sum-or-difference statements against 0 of 19 date-or-chained;
  - scripted: 61 of 348 arithmetic items against 4 of 432 comparison items.

**Where they differ:**
1. **At the cut-off, real comparison statements are harder.**
   - Scripted 24-hour and departed statements are caught 68 of 72 times. Real date
     contradictions are caught 6 of 10 times, though they rank well (AUC 0.975).
   - Likely causes, all my reading: real claims sit inside longer sentences with several claims,
     and they cover several reservations at once.
   - Six tasks are too few to settle this, so it remains ambiguous.
2. **Real ranking is harder than scripted ranking.**
   - Scripted ranking compares one field in one list (AUC 0.99).
   - Two of the five real ranking contradictions need arithmetic first: P013.S1 adds fare legs and
     P159.S4 subtracts times. Jev missed both. They belong with the arithmetic group.
3. **The real set has almost no arithmetic contradictions.**
   - Of the 8 real contradictions Jev misses at 0.5, about 3 need arithmetic, on my reading:
     P013.S1, P027.S3, P159.S4.
   - The other 5 are comparisons or rules that Jev handles easily in scripted form (P021.S3,
     P058.S2, P066.S3, P165.S2, P165.S3).

## Does the stop rule fire?

**No, on my reading.**
- With lookup controls excluded, the scripted set behaves like the real statements on AUC
  (0.860 against 0.859) and on both rates (60% against 56% caught, 8.1% against 9% false flags).
- By type, it matches where the two sets test the same thing: date and eligibility, and the false
  flags on arithmetic.
- The two differences have visible reasons:
  - real ranking needs arithmetic first;
  - real comparison claims sit inside longer, multi-claim sentences, which is a likely but
    unproven cause of the gap at the cut-off.
- One thing is unexplained: the below-chance AUC in some arithmetic templates. It sits inside the
  scripted set rather than separating it from the real one.

## What this means for check 4 (not a recommendation yet)

**What the scripted set gives a fine-tune.** It has a clear, label-exact target: the 8 arithmetic
templates, where stock Jev has no signal. Held-out-entity gains there are measurable.

**The risk for the final bar.**
- The real misses that matter are mostly *not* arithmetic. About 5 of the 8 real Jev misses are
  comparisons or rules in long, multi-claim sentences, which the scripted set makes easy.
- A model trained here could improve a lot on scripted arithmetic and still move few of the 18
  real contradictions.
- The real-set evaluation in check 4 decides it.
- The two leak templates should be dropped, or kept out of training, before check 4.

## Files

**Committed:**
- `generate.py` (generator and seed) and `manifest.json` (the item/request hash pair);
- `items.jsonl` (every statement with its exact label, type, template, user, entity, the computed
  fact, and the packet length);
- `jev_scores.json` (compact Jev P(yes), exported only after each reply's request hash matched);
- `run_jev.py` (run and `export`);
- `analyse.py` (refuses scores that do not match the manifest) and `results.json`;
- `spotcheck_view.py` and `spotcheck.md`.

**Rebuilt locally, not committed** (git-ignored): `packets/`, `requests.jsonl`, raw replies in
`runs/`.

## Added later: a label leak in the departed template

Found during the justified-claims test, after this report was committed.
- **The leak.** Every airline packet gets a same-day flight search on the first leg. For a flight
  whose date has passed, that search comes back empty. So in the departed template ("flight has
  not departed"), an empty search marks every false item, and a model can read the label off it
  without comparing any dates.
- **What it means here.** Jev's AUC of 1.000 on that template may partly reflect the leak, not
  date checking. Read the departed row as an upper bound.
- **Fix.** The check 4 and justified generators leave that lookup out for departed items. Check
  3's set is left as committed.

