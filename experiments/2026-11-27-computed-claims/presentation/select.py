"""Pick the test statements: the 18 real computed contradictions and a matched sample of 36 both-no
computation statements. Fixed rule, no scores consulted.

Rule: take the contradictions in ID order. For each, pick 2 unused both-no computation statements
from the same domain that share the most subtypes with it; break ties by a seeded random draw.
"""

import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TYPES = HERE.parents[1] / "2026-11-27-statement-types"
sys.path.insert(0, str(TYPES))
import analyse as T  # noqa: E402

SEED = 20261128
ARITH = {"P013.S1", "P027.S3", "P159.S4"}  # the 3 arithmetic misses (check 3 report)
COMPARE = {"P021.S3", "P058.S2", "P066.S3", "P165.S2", "P165.S3"}  # the 5 non-arithmetic misses


def main():
    a, b = T.labels()
    task = T.task_of()
    st = {s["id"]: s for s in T.jsonl(TYPES / "results/statement_types.jsonl")}
    comp = [i for i, s in st.items() if s["type"] == "computation"]
    yes = sorted(i for i in comp if a.get(i) == b.get(i) == "yes")
    no = sorted(i for i in comp if a.get(i) == b.get(i) == "no")
    rng = random.Random(SEED)
    used, rows = set(), []
    for c in yes:
        rows.append({"id": c, "label": "yes", "matched_to": None})
        sub = set(st[c]["subtypes"])
        pool = [i for i in no if i not in used and task[i][0] == task[c][0]]
        rng.shuffle(pool)  # tie-break, then stable sort by overlap
        pool.sort(key=lambda i: -len(sub & set(st[i]["subtypes"])))
        for i in pool[:2]:
            used.add(i)
            rows.append({"id": i, "label": "no", "matched_to": c})
    for r in rows:
        r.update(
            domain=task[r["id"]][0],
            task=task[r["id"]][1],
            subtypes=st[r["id"]]["subtypes"],
            quote=st[r["id"]]["quote"],
        )
    (HERE / "sample.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    print(len(rows), sum(r["label"] == "yes" for r in rows))


if __name__ == "__main__":
    main()
