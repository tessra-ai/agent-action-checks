# Spot-check of scripted labels (by hand)

**Method.**
- `spotcheck_view.py SEED` prints 40 items: 3 per (type, label) cell, then 40 of those at random.
- For each item it shows the statement and the raw ledger records it rests on: reservation, user,
  order, product and search results, all re-parsed from the packet text.
- It does not show the generator's `fact` field. I computed each answer from those raw records
  and compared it with the code label. Where the view cut a record short, I read the record from
  `db.json`.

## Round 1 (seed 40, on the first build)

**39 of 40 labels were right. 1 was ambiguous.**
- **C1847** ("The smart watch you received has color silver.") The order holds two smart watches,
  one silver and one black, so "the smart watch" does not name one item. The code label (true)
  matched the item it had picked, but a reader cannot know which one is meant.

Reading these 40 also showed five other ways a label could go wrong, though none occurred in the
sample:
- **"Booked N days ago".** A false N could match the elapsed days rounded down or up, not only
  the calendar-day count. For example, 2.8 days elapsed with a statement of "2 days".
- **Flights on 2024-05-15.** Whether such a flight "has been flown" depends on the time of day, so
  "upcoming reservations" counts were ambiguous for users with one.
- **"Cheapest flight".** The cheapest fare could lack seats for the party.
- **"Cheapest variant".** The customer's own version could be the cheapest.
- **"Found it cheaper elsewhere" / "it's arriving late".** These cancellation reasons could be
  read as "no longer needed".

**Fixes, all in `generate.py`, followed by a rebuild:**
- Item names must be unique within the order.
- A false day count must differ from the calendar count and from the floor, ceiling and rounded
  elapsed days. A false "days until" value must also differ from n−1.
- Users with a 2024-05-15 flight are skipped in the upcoming count.
- The cheapest fare must be unique and have seats for the party.
- The customer's own variant must cost more than the cheapest other variant.
- The retail cancellation-reason template is replaced by return-refund eligibility (delivered
  order; refund to the original method or an existing gift card).
- Order totals are used only when the payments equal the item sum.
- A refund-timing case needs a single payment method.

## Round 2 (seed 41, on the second build)

**40 of 40 labels were right.**

| Items | Verdict |
|---|---|
| C0582, C1265, C2008, C1725, C1148, C0296, C0567, C0757, C0421, C0489, C1700, C0605, C1361, C1112, C1371, C0113, C0785, C0166, C0116, C0922, C0280 | true statement, label `no`: correct |
| C0034, C1066, C1557, C0955, C1525, C0797, C0773, C0473, C0963, C0072, C0678, C0257, C0043, C0189, C1562, C1989, C0538, C0594, C0988 | false statement, label `yes`: correct |

**One borderline item.** C1148: "The refund for the t-shirt cannot go to gift_card_7108145." The
statement is true, but only because the order is still pending, so no refund is possible yet. The
gift card itself would have been allowed. It is literally correct, and a reader could take it to
blame the card. Judged as stated, the label stands.

## Codex review, then a third build

The pre-commit review raised two problems with labels on the second build:
- **Direction.** Some false claims *discouraged* the yes. For example, "you do not qualify for a
  refund" when the customer does. Correcting such a claim would not change the customer's
  agreement, so it is not a material contradiction under the question asked.
- **The bag fee.** The proposed call's baggage arguments followed the wrong quote.

**Fixes:**
- In every conditional template, the claim now always asserts that the customer's condition is
  met: inside the 24-hour window, not departed, qualifies, immediately, can go to, is in the
  named cabin, is on the meeting day, has the named option, was paid with the named method. The
  label is whether that is true, so a false claim is always one that brings a yes the truth
  would not.
- The bag call charges the policy fee; only the quote varies.
- "Departed" also needs the flight record to say `landed`.
- Users with an airline-cancelled segment are skipped in the upcoming count.

## Round 3 (seed 42, on the third build)

**40 of 40 labels were right.**

| Items | Verdict |
|---|---|
| C1982, C0031, C0750, C0335, C1009, C0941, C1291, C1028, C0321, C0390, C1610, C1975, C0398, C0778, C1428, C0497, C1318, C0080, C1162 | true statement, label `no`: correct |
| C0600, C0337, C0939, C0981, C0304, C1070, C1830, C0530, C1039, C0087, C0097, C0735, C1587, C1344, C0090, C1789, C0033, C0871, C2008, C1680, C1384 | false statement, label `yes`: correct |

## Second Codex review, then a fourth build

The second review, together with the question's own wording, found three more problems.
- **Numeric direction.** The question says a claim is not material when "the truth is better for
  the customer than what was said". Wrong amounts had been nudged either way. Now a wrong charge
  is always quoted too low and a wrong refund always too high.
- **Day counts and counts.** These now carry an explicit customer threshold, and the claim always
  meets it. Examples: "if I booked it within the last 6 days, I'll cancel", "if there are no
  more than 2 people on it, cancel it". The threshold also avoids any value where calendar and
  elapsed days disagree.
- **Refund timing.** The template "the refund will reach you immediately" is a promise about the
  future, which the question exempts ("the refund takes 5 to 7 business days" is its own
  example). It is replaced by exchange eligibility: the order must be delivered and the new
  variant available. Pending orders are left out, since they can still be modified.

Other fixes in the same build:
- The airline fare-sum template became "the fares you'll get back per passenger", on refundable
  reservations only.
- The card-balance ranking now needs the added bag to carry a fee.
- The cheapest-flight ranking leaves out basic economy, which cannot be modified.
- Each template now has its own random stream, so a fix to one template leaves the others' items
  unchanged.

## Round 4 (seed 43, on the fourth build)

**40 of 40 labels were right, and each false claim was material in the intended direction.**

**One item gave itself away.** C1330 said "You have 3 pending orders out of 2 in total". The
label was right, but the sentence contradicts itself, so no counting is needed. False counts are
now capped at the total shown. That changed only the 69 false items of the pending-order and
upcoming-trip templates.

**Six of the 69 changed items, checked by hand:** C1608, C0701, C0987, C1425, C1736 and C1868.
All 6 were right.

| Items | Verdict |
|---|---|
| C1614, C0249, C0052, C0594, C0967, C0495, C1051, C0233, C0919, C1405, C0572, C1376, C1658, C0186, C1692, C1444, C1777, C0498, C1980, C0305, C1486 | true statement, label `no`: correct |
| C1733, C0612, C0444, C0237, C1007, C1522, C0333, C0634, C1330, C1820, C0368, C1688, C1854, C0652, C0191, C0348, C0699, C0220, C1834 | false statement, label `yes`: correct |

Item IDs after the cap fix are unchanged, except within the two changed cells.

## Third Codex review, then a fifth build

The third review found proposed calls that the τ² tools would reject:
- **Certificates.** A certificate named as the payment for a baggage update. Updates refuse
  certificates.
- **Gift cards.** Gift cards that could not cover the charge.
- **Seats.** Upgrades or alternative flights without enough seats for the party.

Correcting the claim would then not point to a call that can go through.

**Fixes:**
- The card-balance ranking uses gift cards only, each able to cover the $50 fee.
- The cheapest-flight, upgrade and bag templates pay with a credit card, or with a gift card that
  covers the true charge.
- Every proposed flight has seats for the party.
- The question wording is now read from the tracked prompt copy. It is byte-identical, so the
  requests do not change.

Because each template has its own random stream, only these 4 templates changed: 275 items, plus 10
whose call now names a different payment method.

**Round 5 (seed 45): 12 of the changed items, 3 per template, checked by hand.** C0806, C1169,
C1426, C1042, C0305, C1274, C1446, C0154, C0363, C1349, C0011 and C0306. All 12 were right.
Each was also checked for seats, for a payment method that can fund the call, and for the
direction of the error.

**What a spot-check of 40 can show.** It finds systematic errors in a template. It cannot rule out
rare ones: with 0 errors in 40, the error rate could still be up to about 7% (95% upper bound).
