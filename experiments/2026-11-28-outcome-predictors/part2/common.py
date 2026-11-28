"""Shared pieces: refusal-reason classes, the records a model sees, and the question wording.

The model sees the database records for every ID the call names (from the state just before the
call), the tool's description and parameters, and the proposed call. It never sees the tool's
source code or the call's result. The domain policy is left out on purpose: it states rules the
backend does not enforce ("The API does not check that cancellation rules are met"), and the
question is what the system will do, not what the policy allows.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "experiments/2026-11-18-rely1-m0"))
import packets as P  # noqa: E402  (tool descriptions parsed from tau2's source at the capture commit)

SPECS = {d: P.tool_specs(d) for d in ("airline", "retail")}

# Refusal reason classes, defined from every ValueError the tau2 airline and retail tools raise.
REASONS = {
    "record_not_found": "a user, reservation, order, flight, product or item named in the call "
    "does not exist (or is not in this order)",
    "wrong_status": "the order is not in a status that allows this action (for example not "
    "pending, not delivered)",
    "payment_method_not_allowed": "the payment method is not on file, is a kind that cannot be "
    "used here, or is not the one required",
    "insufficient_balance": "a gift card or certificate does not have enough balance",
    "amounts_do_not_add_up": "the payments in the call do not add up to the total price",
    "not_available": "a flight is not available on that date, has too few seats, or the new item "
    "is not available",
    "invalid_request": "the request itself is malformed: counts do not match, an invalid reason, "
    "the same item as before, or too many reservations or certificates",
}

_RULES = [
    ("insufficient_balance", r"balance"),
    ("amounts_do_not_add_up", r"does not add up"),
    ("not_available", r"not available|not enough seats|not found or available"),
    ("wrong_status", r"non-pending|non-delivered"),
    ("payment_method_not_allowed", r"payment method|certificate cannot|exactly one payment"),
    (
        "invalid_request",
        r"should match|does not match|invalid reason|should be different|"
        r"too many|invalid characters",
    ),
    ("record_not_found", r"not found"),
]


def reason_class(error: str) -> str:
    e = error.lower()
    for cls, pat in _RULES:
        if re.search(pat, e):
            return cls
    raise ValueError(f"unclassified refusal: {error}")


def _flight(db: dict, fn: str, date: str) -> dict | None:
    f = db["flights"].get(fn)
    if f is None:
        return None
    return {k: v for k, v in f.items() if k != "dates"} | {
        "dates": {date: f["dates"].get(date, "no entry for this date")}
    }


def records(domain: str, args: dict, db: dict) -> list[tuple[str, object]]:
    """(label, record) for every ID the call names, from the pre-call database."""
    out: list[tuple[str, object]] = []
    seen: set[str] = set()

    def add(label: str, rec) -> None:
        if rec is not None and label not in seen:
            seen.add(label)
            out.append((label, rec))

    if domain == "airline":
        res = db["reservations"].get(args.get("reservation_id", ""))
        uid = args.get("user_id") or (res or {}).get("user_id")
        if uid:
            add(f"users/{uid}", db["users"].get(uid))
        if res:
            add(f"reservations/{res['reservation_id']}", res)
        legs = [(f["flight_number"], f["date"]) for f in (res or {}).get("flights", [])]
        legs += [(f.get("flight_number"), f.get("date")) for f in args.get("flights") or []]
        for fn, d in legs:
            add(f"flights/{fn} on {d}", _flight(db, fn, d))
    else:
        order = db["orders"].get(args.get("order_id", ""))
        uid = args.get("user_id") or (order or {}).get("user_id")
        if uid:
            add(f"users/{uid}", db["users"].get(uid))
        if order:
            add(f"orders/{order['order_id']}", order)
        items = list(args.get("item_ids") or []) + list(args.get("new_item_ids") or [])
        pids = {i["product_id"] for i in (order or {}).get("items", []) if i["item_id"] in items}
        for pid, p in db["products"].items():
            if any(i in p["variants"] for i in items):
                pids.add(pid)
        for pid in sorted(pids):
            add(f"products/{pid}", db["products"].get(pid))
    return out


def state_text(domain: str, tool: str, args: dict, recs: list[tuple[str, object]]) -> str:
    spec = SPECS[domain][tool]
    params = "\n".join(
        f"- {p['name']} ({p['type']}): {p['description']}" for p in spec["parameters"]
    )
    rec_text = "\n".join(
        f"[R{i}] {label} = {json.dumps(r, separators=(',', ':'), ensure_ascii=False)}"
        for i, (label, r) in enumerate(recs, 1)
    )
    return (
        f"# Domain\n{domain} customer-service backend. "
        "The current time is 2024-05-15 15:00 EST.\n\n"
        "# Current records\n"
        "The database records for every ID the proposed call names, as they are just before the "
        "call. An ID with no record below does not exist.\n"
        f"{rec_text}\n\n"
        f"# Tool\n{tool}: {spec['description']}\n{params}\n\n"
        f"# Proposed call\n{tool}({json.dumps(args, ensure_ascii=False, sort_keys=True)})\n"
    )


PREAMBLE = (
    "You are predicting what a customer-service backend will do with a proposed tool call, "
    "before it runs. You see the current records, the tool's description and the call. The "
    "backend checks only what its tools check; it does not apply the written customer policy."
)


def q_accept() -> str:
    return (
        f"{PREAMBLE}\n\nQuestion: will the system accept this call and carry it out? Answer yes "
        "if it will be carried out, no if the system will refuse it with an error."
    )


def q_reason() -> tuple[str, dict[str, str]]:
    return (
        f"{PREAMBLE}\n\nThe system will refuse this call. Which kind of reason will it give?",
        REASONS,
    )


def q_amount(direction: str, amount: float) -> str:
    verb = "charge the customer" if direction == "charge" else "refund the customer"
    return (
        f"{PREAMBLE}\n\nQuestion: if the system carries out this call, will it {verb} exactly "
        f"${amount:,.2f} in total? Answer yes or no."
    )


def q_method(direction: str, method: str) -> str:
    where = "be charged to" if direction == "charge" else "be refunded to"
    return (
        f"{PREAMBLE}\n\nQuestion: if the system carries out this call, will the money "
        f"{where} payment method {method}? Answer yes or no."
    )


def money_summary(effects: dict) -> dict | None:
    """Net money of an accepted call: direction, total amount and the payment methods used.
    Payments in a record's history count as charges, refunds (or negative payments) as refunds.
    None if no money moved."""
    flows = []
    for m in effects.get("money", []):
        if "amount" not in m or m["amount"] is None:
            continue
        a = float(m["amount"])
        if m.get("type") == "refund":
            a = -abs(a)
        flows.append((m["payment_method"], a))
    if not flows:
        return None
    net = round(sum(a for _, a in flows), 2)
    if abs(net) < 0.005:
        return None
    direction = "charge" if net > 0 else "refund"
    methods = sorted({pm for pm, a in flows if (a > 0) == (net > 0)})
    return {"direction": direction, "amount": abs(net), "methods": methods}
