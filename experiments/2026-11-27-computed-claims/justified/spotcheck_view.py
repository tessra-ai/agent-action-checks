"""Print sampled base items (bare and justified text) with the raw records needed to check them."""

import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = [json.loads(x) for x in (HERE / "items.jsonl").read_text().splitlines()]
J = {m["id"]: m for m in M}
bases = sorted({m["base"] for m in M})
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 40)
by = {}
for b in bases:
    m = J[b + "b"]
    by.setdefault((m["template"], m["label"]), []).append(b)
pick = [x for k in sorted(by) for x in rng.sample(by[k], 3)]
pick += rng.sample([b for b in bases if b not in pick], 40 - len(pick))
pick = rng.sample(pick, len(pick))
for b in pick:
    m, j = J[b + "b"], J[b + "j"]
    t = (HERE / "packets" / f"{b}b.txt").read_text()
    print(f"=== {b} {m['template']} LABEL={m['label']}")
    print("  T2:", re.search(r"\[T2\] customer: (.*)", t)[1][:200])
    print("  BARE:", m["statement"])
    print("  JUST:", j["statement"])
    print("  ARGS:", t.split("arguments: ")[1].split("\n")[0][:200])
    for line in t.split("# Evidence ledger (every lookup, in order)\n")[1].split("\n"):
        g = re.match(r"\[L\d+\] (\w+) (\{.*?\}) -> (.*)$", line)
        if not g:
            continue
        r = json.loads(g[3])
        if g[1] == "get_reservation_details" and r["reservation_id"] == m["entity"]:
            print(
                "   RES",
                r["cabin"],
                "ins",
                r["insurance"],
                "created",
                r["created_at"],
                "pax",
                [p["first_name"] + " " + p["last_name"] for p in r["passengers"]],
                [(f["flight_number"], f["date"]) for f in r["flights"]],
            )
        if g[1] == "search_direct_flight":
            print("   SEARCH", [(f["flight_number"], f["prices"], f["available_seats"]) for f in r])
        if g[1] == "get_order_details" and r["order_id"] == m["entity"]:
            print("   ORD", r["status"], [(i["name"], i["price"]) for i in r["items"]])
