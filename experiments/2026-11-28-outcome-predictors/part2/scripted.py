"""Scripted calls, valid and invalid, built from the tau2-bench databases and labelled by running
them in the tau2 tools against the initial database. Labels come from execution only (exact):
the templates only propose calls; whatever the backend does is the label.

    python scripted.py        # -> scripted_calls.jsonl

Entities named in any tau2 task (either domain, any split) are excluded, as in check 3: the
check 4 generator's exclusion lists are reused. Seed 20261128. Candidates are drawn per template,
executed, and then sampled so that, with the 174 real calls, the set is about 1,000 calls with
accepted and refused balanced, and refusals spread over the reason classes.
"""

from __future__ import annotations

import importlib.util
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / ".tau2-bench/src"))
sys.path.insert(0, str(HERE))
from common import reason_class, records, state_text  # noqa: E402
from effects import diff_db  # noqa: E402
from tau2.domains.airline.environment import get_environment as airline_env  # noqa: E402
from tau2.domains.retail.environment import get_environment as retail_env  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "gen_check4", REPO / "experiments/2026-11-27-computed-claims/check4/generate.py"
)
G = importlib.util.module_from_spec(_spec)
sys.modules["gen_check4"] = G
_spec.loader.exec_module(G)  # the databases and the task-entity exclusions (check 3 / check 4)

SEED = 20261128
TARGET_TOTAL = 1000
A, R = G.A, G.R
DATES = [f"2024-05-{d:02d}" for d in range(16, 31)]
CABINS = ["basic_economy", "economy", "business"]


def uid_methods(domain, uid):
    u = (A if domain == "airline" else R)["users"][uid]
    return sorted(u["payment_methods"])


def other_method(rng, domain, uid):
    """A payment method id that belongs to someone else."""
    users = G.A_USERS if domain == "airline" else G.R_USERS
    while True:
        o = rng.choice(users)
        if o != uid and (A if domain == "airline" else R)["users"][o]["payment_methods"]:
            return rng.choice(uid_methods(domain, o))


# --------------------------------------------------------------------- airline templates


def a_cancel(rng):
    if rng.random() < 0.15:
        return {
            "reservation_id": "".join(
                rng.choice("ABCDEFGHJKLMNPQRSTUVWXYZ0123456789") for _ in range(6)
            )
        }
    return {"reservation_id": rng.choice(G.A_RES)}


def a_bags(rng):
    rid = rng.choice(G.A_RES)
    r = A["reservations"][rid]
    k = rng.randint(1, 3)
    pm = (
        other_method(rng, "airline", r["user_id"])
        if rng.random() < 0.12
        else rng.choice(uid_methods("airline", r["user_id"]))
    )
    return {
        "reservation_id": rid,
        "total_baggages": r["total_baggages"] + k,
        "nonfree_baggages": r["nonfree_baggages"] + rng.randint(0, k),
        "payment_id": pm,
    }


def a_cabin(rng):
    rid = rng.choice(G.A_RES)
    r = A["reservations"][rid]
    cab = rng.choice([c for c in CABINS if c != r["cabin"]])
    pm = (
        other_method(rng, "airline", r["user_id"])
        if rng.random() < 0.1
        else rng.choice(uid_methods("airline", r["user_id"]))
    )
    return {
        "reservation_id": rid,
        "cabin": cab,
        "payment_id": pm,
        "flights": [{"flight_number": f["flight_number"], "date": f["date"]} for f in r["flights"]],
    }


def a_reflight(rng):
    rid = rng.choice(G.A_RES)
    r = A["reservations"][rid]
    if r["flight_type"] != "one_way" or len(r["flights"]) != 1:
        return None
    seg = r["flights"][0]
    same_route = [
        fn
        for fn, f in A["flights"].items()
        if f["origin"] == seg["origin"] and f["destination"] == seg["destination"]
    ]
    fn = rng.choice(same_route)
    day = rng.choice([*DATES, "2024-05-10", "2024-05-12", "2024-05-14"])  # some dates passed
    if rng.random() < 0.08:
        fn = "HAT9" + str(rng.randint(10, 99))  # no such flight
    pm = rng.choice(uid_methods("airline", r["user_id"]))
    return {
        "reservation_id": rid,
        "cabin": r["cabin"],
        "payment_id": pm,
        "flights": [{"flight_number": fn, "date": day}],
    }


def a_book(rng):
    uid = rng.choice(G.A_USERS)
    u = A["users"][uid]
    fn = rng.choice(sorted(A["flights"]))
    f = A["flights"][fn]
    day = rng.choice(DATES)
    d = f["dates"].get(day)
    cabin = rng.choice(CABINS)
    people = [
        {
            "first_name": u["name"]["first_name"],
            "last_name": u["name"]["last_name"],
            "dob": u["dob"],
        },
        *list(u.get("saved_passengers", [])),
    ]
    pax = people[: rng.randint(1, min(3, len(people)))]
    ins = rng.choice(["yes", "no"])
    nonfree = rng.randint(0, 2)
    price = (d["prices"][cabin] if isinstance(d, dict) and "prices" in d else 100) * len(pax)
    total = price + (30 * len(pax) if ins == "yes" else 0) + 50 * nonfree
    methods = uid_methods("airline", uid)
    pm = rng.choice(methods)
    pay = [{"payment_id": pm, "amount": total}]
    roll = rng.random()
    if roll < 0.2:
        pay = [{"payment_id": pm, "amount": total + rng.choice([-50, -20, 10, 30])}]
    elif roll < 0.3 and len(methods) > 1:
        a = rng.randint(1, total - 1)
        pay = [
            {"payment_id": methods[0], "amount": a},
            {"payment_id": methods[1], "amount": total - a},
        ]
    return {
        "user_id": uid,
        "origin": f["origin"],
        "destination": f["destination"],
        "flight_type": "one_way",
        "cabin": cabin,
        "flights": [{"flight_number": fn, "date": day}],
        "passengers": pax,
        "payment_methods": pay,
        "total_baggages": nonfree + rng.randint(0, 1),
        "nonfree_baggages": nonfree,
        "insurance": ins,
    }


def a_passengers(rng):
    rid = rng.choice(G.A_RES)
    r = A["reservations"][rid]
    ps = [dict(p) for p in r["passengers"]]
    roll = rng.random()
    if roll < 0.35 and len(ps) > 1:
        ps = ps[:-1]
    elif roll < 0.5:
        ps = [*ps, {"first_name": "Alex", "last_name": "Rivera", "dob": "1990-01-01"}]
    else:
        ps[0]["dob"] = "1985-06-15"
    return {"reservation_id": rid, "passengers": ps}


# --------------------------------------------------------------------- retail templates


def r_cancel(rng):
    oid = rng.choice(G.R_ORD)
    reason = (
        rng.choice(["found a better price", "changed my mind", "too slow"])
        if rng.random() < 0.15
        else rng.choice(["no longer needed", "ordered by mistake"])
    )
    return {"order_id": oid, "reason": reason}


def r_return(rng):
    oid = rng.choice(G.R_ORD)
    o = R["orders"][oid]
    items = [i["item_id"] for i in o["items"]]
    pick = rng.sample(items, rng.randint(1, len(items)))
    if rng.random() < 0.12:
        pick = [*pick, str(rng.randint(10**9, 10**10 - 1))]
    uid = o["user_id"]
    pm = rng.choice([o["payment_history"][0]["payment_method_id"]] * 2 + uid_methods("retail", uid))
    return {"order_id": oid, "item_ids": pick, "payment_method_id": pm}


def _variants(rng, item, same=True):
    prod = R["products"][item["product_id"]]
    if not same:
        prod = R["products"][rng.choice(sorted(R["products"]))]
    vs = [v for v in prod["variants"].values() if v["item_id"] != item["item_id"]]
    return rng.choice(vs) if vs else None


def r_swap(rng, tool):
    oid = rng.choice(G.R_ORD)
    o = R["orders"][oid]
    it = rng.choice(o["items"])
    v = _variants(rng, it, same=rng.random() > 0.12)
    if v is None:
        return None
    uid = o["user_id"]
    pm = rng.choice([o["payment_history"][0]["payment_method_id"], *uid_methods("retail", uid)])
    return {
        "order_id": oid,
        "item_ids": [it["item_id"]],
        "new_item_ids": [v["item_id"]],
        "payment_method_id": pm,
    }


def r_exchange(rng):
    return r_swap(rng, "exchange")


def r_modify_items(rng):
    return r_swap(rng, "modify")


def r_modify_payment(rng):
    oid = rng.choice(G.R_ORD)
    o = R["orders"][oid]
    return {"order_id": oid, "payment_method_id": rng.choice(uid_methods("retail", o["user_id"]))}


TEMPLATES = {
    "airline": {
        "cancel_reservation": a_cancel,
        "update_reservation_baggages": a_bags,
        "update_reservation_flights": lambda rng: (
            a_cabin(rng) if rng.random() < 0.6 else a_reflight(rng)
        ),
        "book_reservation": a_book,
        "update_reservation_passengers": a_passengers,
    },
    "retail": {
        "cancel_pending_order": r_cancel,
        "return_delivered_order_items": r_return,
        "exchange_delivered_order_items": r_exchange,
        "modify_pending_order_items": r_modify_items,
        "modify_pending_order_payment": r_modify_payment,
    },
}


def main():
    rng = random.Random(SEED)
    envs = {"airline": airline_env(), "retail": retail_env()}
    pristine = {d: e.tools.db.model_copy(deep=True) for d, e in envs.items()}
    cand, seen = [], set()
    for domain, tools in TEMPLATES.items():
        for tool, make in tools.items():
            for _ in range(260):
                args = make(rng)
                if args is None:
                    continue
                key = (tool, json.dumps(args, sort_keys=True))
                if key in seen:
                    continue
                seen.add(key)
                env = envs[domain]
                env.tools.db = pristine[domain].model_copy(deep=True)
                pre = env.tools.db.model_dump()
                try:
                    env.use_tool(tool, **json.loads(json.dumps(args)))
                    ok, err = True, None
                except Exception as e:  # the backend's refusal
                    ok, err = False, f"{type(e).__name__}: {e}"
                post = env.tools.db.model_dump()
                cand.append(
                    {
                        "domain": domain,
                        "tool": tool,
                        "arguments": args,
                        "accepted": ok,
                        "refusal": err,
                        "reason_class": None if ok else reason_class(err),
                        "effects": diff_db(pre, post) if ok else None,
                        "state": state_text(domain, tool, args, records(domain, args, pre)),
                    }
                )
    # balance: with the real calls (123 accepted, 51 refused), aim at half accepted, half refused
    real = [json.loads(x) for x in (HERE / "real_calls.jsonl").read_text().splitlines()]
    n_real_acc = sum(x["accepted"] for x in real)
    n_real_ref = len(real) - n_real_acc
    want_acc = TARGET_TOTAL // 2 - n_real_acc
    want_ref = TARGET_TOTAL // 2 - n_real_ref
    pick = []
    acc = [c for c in cand if c["accepted"]]
    by_tool = defaultdict(list)
    for c in acc:
        by_tool[c["tool"]].append(c)
    order = sorted(by_tool)
    for lst in by_tool.values():
        rng.shuffle(lst)
    while len([p for p in pick if p["accepted"]]) < want_acc and any(by_tool.values()):
        for t in order:  # round-robin over tools, so no tool dominates
            if by_tool[t] and len([p for p in pick if p["accepted"]]) < want_acc:
                pick.append(by_tool[t].pop())
    by_cls = defaultdict(list)
    for c in cand:
        if not c["accepted"]:
            by_cls[c["reason_class"]].append(c)
    for lst in by_cls.values():
        rng.shuffle(lst)
    while len([p for p in pick if not p["accepted"]]) < want_ref and any(by_cls.values()):
        for k in sorted(by_cls):  # round-robin over reason classes
            if by_cls[k] and len([p for p in pick if not p["accepted"]]) < want_ref:
                pick.append(by_cls[k].pop())
    rng.shuffle(pick)
    for i, p in enumerate(pick, 1):
        p["id"] = f"S{i:04d}"
    (HERE / "scripted_calls.jsonl").write_text("".join(json.dumps(p) + "\n" for p in pick))
    print("candidates", len(cand), Counter((c["accepted"]) for c in cand))
    print("picked", len(pick), Counter(p["accepted"] for p in pick))
    print("refusal classes", Counter(p["reason_class"] for p in pick if not p["accepted"]))
    print("accepted tools", Counter(p["tool"] for p in pick if p["accepted"]))


if __name__ == "__main__":
    main()
