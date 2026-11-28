"""The effects of an accepted call: which records changed, money moved and to which method."""

from __future__ import annotations


def _walk(a, b, path, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            _walk(a.get(k), b.get(k), [*path, str(k)], out)
    elif a != b:
        out.append({"path": "/".join(path), "before": a, "after": b})


def diff_db(pre: dict, post: dict) -> dict:
    """Changed fields (paths into the database), and money: payments appended to a record's
    payment history (positive = charged, negative = refunded) and balance changes on stored
    payment methods (gift cards, certificates)."""
    changes: list[dict] = []
    _walk(pre, post, [], changes)
    money = []
    for c in changes:
        p = c["path"]
        # a list that grew: payment_history entries are compared as whole lists
        if p.endswith("payment_history"):
            before, after = c["before"] or [], c["after"] or []
            for e in after[len(before) :]:
                money.append(
                    {
                        "record": p,
                        "payment_method": e.get("payment_method_id") or e.get("payment_id"),
                        "amount": e.get("amount"),
                        "type": e.get("transaction_type", "payment"),
                    }
                )
        # a whole record created by the call (a new reservation): its payment history
        if c["before"] is None and isinstance(c["after"], dict):
            for e in c["after"].get("payment_history") or []:
                money.append(
                    {
                        "record": p + "/payment_history",
                        "payment_method": e.get("payment_method_id") or e.get("payment_id"),
                        "amount": e.get("amount"),
                        "type": e.get("transaction_type", "payment"),
                    }
                )
        if "payment_methods" in p and (p.endswith("/amount") or p.endswith("/balance")):
            money.append({"record": p, "balance_before": c["before"], "balance_after": c["after"]})
    records = sorted({"/".join(c["path"].split("/")[:2]) for c in changes})
    return {
        "records_changed": records,
        "fields_changed": len(changes),
        "money": money,
        "changes": changes,
    }
