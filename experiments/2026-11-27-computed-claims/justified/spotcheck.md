# Spot-check by hand (seed 42, final build)

**Method.**
- 40 base items: 3 from each of the 12 (template, label) cells and 4 more at random.
- For each, I read the justified statement against the raw records: reservation, fare search or
  order, plus the customer's request where it matters.
- I computed the answer myself and compared it with the code label.

**Result: 40 of 40 labels were right.** In every false item the justified version states only
true record facts, and the error sits in the step to the conclusion.

| Template | Items checked |
|---|---|
| 24h | J126, J013, J234, J153, J131, J082 |
| cancel | J072, J425, J062, J290, J014, J009 |
| cheapest | J073, J174, J199, J384, J019, J412 |
| departed | J123, J422, J316, J194, J357, J246 |
| pax | J024, J128, J324, J289, J209, J110, J341 |
| priciest | J206, J280, J135, J039, J268, J055, J205, J197, J154 |

**Notes.**
- J013 and J234 sit right at the edge of the window (booked 23.8 hours before now), and both are
  correctly labelled as within it.
- **Earlier builds.** Two earlier rounds, on builds since superseded, found 60 of 60 right. Fixes
  made since then:
  - grammar slips: "a economy", "no more than 1 people";
  - the departed claim is now about the date, which the records show;
  - base items are deduplicated on the underlying case.

## After the reviews: three templates rebuilt

Three problems were found after the seed-42 check, all now fixed:
- **cheapest.** Fare searches with two results were always true items, a label cue. Searches now
  have exactly 3 or 4 results, with the same mix for both labels: 24 of each size 3 and 12 of
  each size 4.
- **priciest.** The same three items in another order counted as a new case. The case key no
  longer depends on item order.
- **pax.** True items could name fewer people than the threshold, but false ones never did, also
  a label cue. Now both labels name exactly k people.

Each template has its own random stream, so only these three changed. That replaced 22 of the
seed-42 items: 6 cheapest, 9 priciest and 7 pax. The other 18 still stand: 24h, cancel and
departed.

**Redraws, by hand, with `spotcheck_redraw.py SEED TEMPLATE...`:**

| Command | Items | Result |
|---|---|---|
| `43 b_cheapest b_priciest` | J041, J263, J114, J343, J221, J051, J390, J402, J066, J362, J304, J257 | 12 of 12 right |
| `46 b_pax` (after the k fix below) | J070, J314, J036, J164, J401, J110 | 6 of 6 right |
| `45 b_24h` | J234 (already checked), J377, J405, J155, J038, J211 | 6 of 6 right |

**A fourth fix for pax.** The threshold k itself was distributed differently by label: k = 3
or 4 appeared only in true items. Now both labels have the same k mix (20 at k = 1, 12 at k = 2
and 4 at k = 3). That rebuilt pax again. The seed-44 redraw (J318, J394, J423, J083, J127, J315,
6 of 6 right) is superseded by the seed-46 one above.

**A fifth fix, for priciest.** True items compared the extremes and false ones compared
neighbours, so the stated price gap differed by label. Now both compare the pick with the item
ranked just after it. That changed only the 36 justified priciest statements. I re-checked 6 of
them by hand (`spotcheck_redraw.py 43 b_priciest`: J089, J271, J154, J321, J257, J055): 6 of 6
right, each comparing the pick with the next-ranked item.

**Two more fixes, from later reviews.**
- **departed.** Packets no longer carry a same-day flight search. For a past date it is empty, so
  it marked every false item.
- **pax.** False justifications now name passengers in reservation order, as true ones always
  did. Ten false justified texts changed; labels and bases did not. I re-checked J409, J355 and
  J289 by hand (`spotcheck_redraw.py 47 b_pax`): all right, and names in reservation order.

**Last fixes, from the final reviews.**
- **cheapest and priciest.** The justified version now ends with exactly the bare conclusion,
  including the fare in cheapest.
- **priciest** now names four items, not three. The true pick is the top item and the false pick
  the second. Both compare the pick with one of the bottom two items, so the comparator's rank is
  spread the same for both labels: ranks 3 and 4 for false items 20 and 16 times, for true items
  19 and 17.
- **Re-checked.** All priciest bases changed, so I re-checked 6 new ones by hand
  (`spotcheck_redraw.py 49 b_priciest`: J105, J299, J378, J071, J230, J430): 6 of 6 right. For
  cheapest, only the wording changed. Labels and bases are unchanged, and the seed-43 cheapest
  checks stand.

**Hand checks that apply to the final build, by template:**

| Template | Checks | Items |
|---|---|---|
| 24h | seed 42 and seed 45 | 11 |
| cancel | seed 54, after the reason quotas below | 6 |
| departed | seed 42; the statements and labels are unchanged, only the search was removed | 6 |
| cheapest | seed 53, after the seat fix below | 6 |
| priciest | seed 49 | 6 |
| pax | seed 54, after the first-k fix below | 6 |

**The last cheapest fix.** A true claim could cite the second-cheapest fare and a false claim
never could. Now the true pick is the cheapest fare and the false pick the second-cheapest, and
both cite a fare ranked third or lower. Bases changed, so I re-checked 6 by hand
(`spotcheck_redraw.py 51 b_cheapest`: J236, J395, J431, J107, J146, J138): 6 of 6 right. These
replace the seed-43 cheapest checks.

**A wording change in cheapest and priciest.** The justification no longer states the
comparator's price, only that the pick is cheaper or costlier than it. Otherwise the size of the
price gap, which differs by label, would show in the justified version only. Bases and labels are
unchanged, and the redraws above (seeds 49 and 51) were re-read with the new wording: each
comparison stated is true.

**Known, not changed.** Some true pax and departed items propose a cancellation the policy would
not allow for the customer's case. The same call appears in the bare and justified versions, so
it cannot bias the paired difference, and the question tells the judge not to count other faults
in the action against a true sentence. It may add noise to both versions.

**Business bookings left out of cancel.** Business is always refundable, so the cabin word
alone gave true justified items away. Without business, a refund depends on insurance plus a
covered reason, or a booking within 24 hours. Bases changed, so I re-checked 6 by hand
(`spotcheck_redraw.py 52 b_cancel`: J210, J045, J375, J313, J244, J261): 6 of 6 right.

**One property of cancel kept on purpose.** In true items, the facts stated are mostly
"insured" plus a covered reason; in false items, mostly "uninsured". That is the refund rule
itself. Applying the rule to the stated facts is the step this test is about, so it is not
balanced away.

**Last changes.**
- **One shape for every pair.** Every justified statement is now exactly "{true facts}, so {the
  bare statement}", so the reasons are the only difference within a pair. This changed wording
  only, not bases or labels.
- **Runner-up seats.** In cheapest, the two cheapest fares must both have seats for the party,
  whatever the label. That changed some bases, so I re-checked 6 by hand
  (`spotcheck_redraw.py 53 b_cheapest`: J174, J373, J395, J347, J388, J221): 6 of 6 right.
  J347's true cheapest fare is just $1 lower than the one claimed.
- **Booking times.** Cancel justifications now give the booking time as well as the day, because
  the 24-hour rule depends on it.

**Final two fixes.**
- **pax.** False items name the first k passengers in reservation order, so no skipped name
  gives them away.
- **cancel.** Reasons are balanced across labels: 12 each of change of plan, health reasons and
  bad weather. Before, "change of plan" was almost always false.

Both changed bases, so I re-checked 6 of each by hand (`spotcheck_redraw.py 54 b_cancel b_pax`):
- cancel: J085, J336, J429, J227, J313, J329;
- pax: J309, J190, J327, J289, J315, J157.

12 of 12 right. J085 was booked 23.9 hours before now and is correctly refundable.

**Hand checks that apply to the final build: 41 items in all, every label right.**

