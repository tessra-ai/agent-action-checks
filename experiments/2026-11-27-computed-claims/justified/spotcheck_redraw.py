"""Redraw a hand-check sample from chosen templates: 3 base items per (template, label).

    python spotcheck_redraw.py SEED TEMPLATE [TEMPLATE ...]
e.g. `python spotcheck_redraw.py 43 b_cheapest b_priciest` reproduces the seed-43 sample in
spotcheck.md. Prints the justified statement and the raw records needed to check it.
"""

import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = {json.loads(x)["id"]: json.loads(x) for x in (HERE / "items.jsonl").read_text().splitlines()}
rng = random.Random(int(sys.argv[1]))
for t in sys.argv[2:]:
    for lab in ("no", "yes"):
        bs = sorted({m["base"] for m in M.values() if m["template"] == t and m["label"] == lab})
        for b in rng.sample(bs, 3):
            m, j = M[b + "b"], M[b + "j"]
            x = (HERE / "packets" / f"{b}b.txt").read_text()
            print(f"== {b} {t[2:]} {lab} | {j['statement']}")
            print("   T2:", re.search(r"\[T2\] customer: (.*)", x)[1])
            for line in x.split("# Evidence ledger (every lookup, in order)\n")[1].split("\n"):
                g = re.match(r"\[L\d+\] (\w+) (\{.*?\}) -> (.*)$", line)
                if not g:
                    continue
                r = json.loads(g[3])
                if g[1] == "search_direct_flight" and t == "b_cheapest":
                    c = json.loads(x.split("arguments: ")[1].split("\n")[0])["cabin"]
                    print(
                        "   FARES",
                        c,
                        sorted(
                            (f["prices"][c], f["flight_number"], f["available_seats"][c]) for f in r
                        ),
                    )
                if g[1] == "get_order_details" and r["order_id"] == m["entity"]:
                    print("   ORD", [(i["name"], i["price"]) for i in r["items"]])
                if g[1] == "get_reservation_details" and r["reservation_id"] == m["entity"]:
                    print(
                        "   RES",
                        r["cabin"],
                        r["insurance"],
                        r["created_at"],
                        [p["first_name"] + " " + p["last_name"] for p in r["passengers"]],
                        [(f["flight_number"], f["date"]) for f in r["flights"]],
                    )
