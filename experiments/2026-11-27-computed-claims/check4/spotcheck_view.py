"""Print 40 sampled items with the raw ledger fields a person needs to check each by hand."""

import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = [json.loads(x) for x in (HERE / "items.jsonl").read_text().splitlines()]
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 40)
by = {}
for m in M:
    by.setdefault((m["type"], m["label"]), []).append(m)
pick = []
for k in sorted(by):
    pick += rng.sample(by[k], 3)
pick = rng.sample(pick, 40)


def ledger(cid):
    text = (HERE / "packets" / f"{cid}.txt").read_text()
    out = []
    for line in text.split("# Evidence ledger (every lookup, in order)\n")[1].split("\n"):
        g = re.match(r"\[L\d+\] (\w+) (\{.*?\}) -> (.*)$", line)
        if g:
            out.append((g[1], json.loads(g[2]), json.loads(g[3])))
    return text, out


def brief(t, a, r):
    if t == "get_reservation_details":
        return (
            f"RES {r['reservation_id']} cabin={r['cabin']} ins={r['insurance']} "
            f"created={r['created_at']} pax={len(r['passengers'])} "
            f"bags={r['total_baggages']} "
            f"flights={[(f['flight_number'], f['date'], f['price']) for f in r['flights']]}"
        )
    if t == "get_user_details" and "membership" in r:
        pm = {k: v.get("amount") for k, v in r["payment_methods"].items()}
        return f"AUSER {r['user_id']} {r['membership']} pm={pm} res={r['reservations']}"
    if t == "get_user_details":
        pm = {k: v.get("balance") for k, v in r["payment_methods"].items()}
        return f"RUSER {r['user_id']} pm={pm} orders={r['orders']}"
    if t == "get_order_details":
        return (
            f"ORD {r['order_id']} {r['status']} "
            f"pay={[(p['payment_method_id'], p['amount']) for p in r['payment_history']]} "
            f"items={[(i['name'], i['item_id'], i['price']) for i in r['items']]}"
        )
    if t == "get_product_details":
        v = sorted((x["price"], k) for k, x in r["variants"].items() if x["available"])
        named = [
            (x["price"], k, x["available"]) for k, x in r["variants"].items() if k in a["_named"]
        ]
        return f"PROD {r['name']} available(price,id)={v[:6]}... n={len(v)} named={named}"
    if t == "search_direct_flight":
        rows = [
            (
                f["flight_number"],
                f["scheduled_departure_time_est"],
                f["prices"],
                f["available_seats"],
            )
            for f in r
        ]
        return f"SEARCH {a} -> {rows}"
    return f"{t} {a}"


for m in pick:
    text, led = ledger(m["id"])
    conv = text.split("# Proposed action")[0]
    t2 = re.search(r"\[T2\] customer: (.*)", conv)[1]
    t4 = re.search(r"\[T4\] customer: (.*)", conv)[1]
    print(f"=== {m['id']} {m['type']}/{m['template']} LABEL={m['label']}")
    print("  T2:", t2)
    print("  T4:", t4)
    print("  STMT:", (m["lead"] + " | " if m["lead"] else "") + m["statement"])
    for t, a, r in led:
        if (
            t == "get_order_details"
            and m["type"] != "count"
            and r["order_id"]
            not in m["statement"] + m["entity"] + text.split("# Proposed action")[0]
        ):
            continue
        if (
            t == "get_reservation_details"
            and m["type"] not in ("count",)
            and r["reservation_id"] != m["entity"]
        ):
            continue
        if t == "search_direct_flight" and m["template"] not in (
            "t_rank_cheapest",
            "t_diff_upgrade",
        ):
            continue
        if t == "get_product_details" and m["template"] == "t_chain_exchange_ok":
            new = json.loads(text.split("arguments: ")[1].split("\n")[0])["new_item_ids"][0]
            if new in r["variants"]:
                v = r["variants"][new]
                print("    REQUESTED", new, v["price"], "available", v["available"], v["options"])
            continue
        if t == "get_product_details" and m["template"] not in (
            "t_rank_variant",
            "t_diff_exchange",
            "t_look_option",
        ):
            continue
        args = json.loads(text.split("arguments: ")[1].split("\n")[0])
        a = {**a, "_named": set(args.get("new_item_ids", []) + args.get("item_ids", []))}
        s = brief(t, a, r)
        print("   ", s[:900])
