"""Justified vs bare: stock Jev by template and form, with the paired difference.

Labels are exact (set by code). Cut-off p >= 0.5, as in checks 3 and the presentation test.
Paired difference: for each base item, P(yes | justified) - P(yes | bare); mean with a 95%
bootstrap interval that resamples whole users. "Lost" = contradictions caught bare but missed
justified; "gained" = the reverse.
"""

import hashlib
import json
import random
from collections import defaultdict
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
CUT = 0.5
BAND = (0.27, 0.46)  # where the real comparison misses sat (presentation test)
TEMPLATES = ["b_24h", "b_departed", "b_cancel", "b_cheapest", "b_priciest", "b_pax"]


def auc(pos, neg):
    if not pos or not neg:
        return None
    w = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return round(w / (len(pos) * len(neg)), 3)


def boot(rows, stat, draws=2000, seed=0):
    by = defaultdict(list)
    for r in rows:
        by[r["user"]].append(r)
    ks = sorted(by)
    rng = random.Random(seed)
    out = sorted(
        v
        for v in (stat([r for _ in ks for r in by[rng.choice(ks)]]) for _ in range(draws))
        if v is not None
    )
    return [round(out[int(0.025 * len(out))], 3), round(out[int(0.975 * len(out)) - 1], 3)]


def load():
    man = json.loads((HERE / "manifest.json").read_text())
    items = (HERE / "items.jsonl").read_bytes()
    if hashlib.sha256(items).hexdigest() != man["items_sha256"]:
        raise SystemExit("items.jsonl does not match manifest.json")
    jev = json.loads((HERE / "jev_scores.json").read_text())
    if jev["requests_sha256"] != man["requests_sha256"]:
        raise SystemExit("jev_scores.json was exported for different requests")
    rows = [json.loads(x) for x in items.decode().splitlines()]
    for r in rows:
        r["p"] = jev["p_yes"][r["id"]]
        r["y"] = r["label"] == "yes"
    return rows


def cell(rows):
    pos = [r["p"] for r in rows if r["y"]]
    neg = [r["p"] for r in rows if not r["y"]]
    return {
        "caught": sum(p >= CUT for p in pos),
        "of": len(pos),
        "false_flags": sum(p >= CUT for p in neg),
        "of_true": len(neg),
        "auc": auc(pos, neg),
        "median_p_contradiction": round(median(pos), 3) if pos else None,
        "in_real_miss_band": sum(BAND[0] <= p <= BAND[1] for p in pos),
    }


def paired(rows):
    """rows: both forms of some base items. Returns per-base differences and counts."""
    by = defaultdict(dict)
    for r in rows:
        by[r["base"]][r["form"]] = r
    pairs = [(v["bare"], v["just"]) for v in by.values()]
    diff = [{"user": b["user"], "y": b["y"], "d": j["p"] - b["p"]} for b, j in pairs]
    out = {}
    for lab, name in ((True, "contradictions"), (False, "true_statements")):
        ds = [x for x in diff if x["y"] == lab]

        def mean(rs):
            return sum(x["d"] for x in rs) / len(rs) if rs else None

        out[name] = {"mean_diff": round(mean(ds), 3), "ci95": boot(ds, mean)}
    con = [(b, j) for b, j in pairs if b["y"]]
    out["lost"] = sum(b["p"] >= CUT > j["p"] for b, j in con)
    out["gained"] = sum(j["p"] >= CUT > b["p"] for b, j in con)
    tru = [(b, j) for b, j in pairs if not b["y"]]
    out["new_false_flags"] = sum(j["p"] >= CUT > b["p"] for b, j in tru)
    out["removed_false_flags"] = sum(b["p"] >= CUT > j["p"] for b, j in tru)
    return out


def main():
    rows = load()
    res = {"cut": CUT, "by_template": {}}
    for t in [*TEMPLATES, "all"]:
        rs = rows if t == "all" else [r for r in rows if r["template"] == t]
        res["by_template"][t] = {
            "bare": cell([r for r in rs if r["form"] == "bare"]),
            "justified": cell([r for r in rs if r["form"] == "just"]),
            "paired": paired(rs),
        }
    (HERE / "results.json").write_text(json.dumps(res, indent=1) + "\n")
    for t, v in res["by_template"].items():
        print(t, "BARE", v["bare"], "\n   JUST", v["justified"], "\n   PAIR", v["paired"])


if __name__ == "__main__":
    main()
