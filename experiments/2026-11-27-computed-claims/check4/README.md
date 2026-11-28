# Check 4 training set (built, not yet used)

**What it is.** `generate.py` is the check 3 generator (`../check3/generate.py`) with the fixes the
check 3 report listed. Check 3's own set, scores and hashes are untouched and still rebuild from
`../check3`.

**Fixes:**
- **Exchanges are payable.** Exchange calls (both the price-difference and the eligibility
  templates) use the order's original payment method only when it can cover any price increase.
  A gift card must have the balance. In check 3, 5 items failed this.
- **The cheapest-flight move changes the day.** In check 3, C1797 "moved" to the flight already
  booked.
- **No ambiguous upcoming counts.** The upcoming-trip count leaves out users with a partly flown
  trip. In check 3, 16 of 72 items were ambiguous.
- **Wrong amounts always exist.** A wrong amount is drawn only from feasible slips, and an item is
  skipped when none exists. The old loop could hang on charges under $0.50.
- **No date leak for the departed template.** Its claim is about the date ("has not passed
  yet"), which the records show, and the same-day flight search is left out of
  departed packets, because it is empty exactly when the date has passed.
- **The two leak templates are dropped.**
  - One order's refund total, which equals its payment amount in the record.
  - The bag fee, where the proposed call shows the charged-bag count.

  The sum and chained types keep 144 statements per label, spread over their remaining templates.

**Checks:**
- **By script:** 0 items left with an unfunded exchange, a same-day move, a mixed-trip user or a
  leak template. 0 items touch a τ² task entity.
- **By hand** (`spotcheck_view.py 50`, the changed and enlarged templates): 11 of 11 right, each
  also material in the intended direction. The items are C1829, C0472, C1314, C0658, C0913,
  C1717, C1815, C0768, C1504, C0448 and C0417.

**Build.** `python generate.py` writes `items.jsonl`, `manifest.json` (the item and request
hashes), `requests.jsonl` and `packets/`. The last two are git-ignored.
- 2,016 statements: 7 types × true/false × 144.
- Requests sha256 `b4a314e3…`.

**Status.** Nothing has been trained or scored on this set. Check 4 needs your go.
