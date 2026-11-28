"""Check 3 analysis: stock Jev on the scripted set, by type, next to the real computation
statements.

Scripted labels are exact (set by code). Real labels are the two frontier labellers' consensus
(provisional, model-labelled). Cut-off 0.5, applied as p >= 0.5, as in the real-statement reports.
Intervals: 95% bootstrap, resampling whole users (scripted) or whole tasks (real).
"""

from __future__ import annotations

import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
TYPES_DIR = HERE.parents[1] / "2026-11-27-statement-types"
CUT = 0.5
TYPES = ["date", "ranking", "sum", "difference", "count", "chained", "lookup"]
# Post-hoc grouping, chosen after seeing the per-template results (say so when reporting it).
ARITH = {
    "t_date_daysago",
    "t_date_daysuntil",
    "t_sum_fares",
    "t_sum_two_orders",
    "t_diff_exchange",
    "t_diff_keep",
    "t_diff_upgrade",
    "t_count_upcoming",
}
LOOK = {"t_look_cabin", "t_look_date", "t_look_option", "t_look_payment"}
LEAK = {"t_sum_order", "t_chain_bags"}  # the answer also sits in the record or in the call


def auc(pos: list[float], neg: list[float]) -> float | None:
    """Mann-Whitney AUC with tied scores counted as half, via average ranks."""
    if not pos or not neg:
        return None
    allv = sorted([(v, 1) for v in pos] + [(v, 0) for v in neg])
    rank_sum, i = 0.0, 0
    while i < len(allv):
        j = i
        while j < len(allv) and allv[j][0] == allv[i][0]:
            j += 1
        avg = (i + j + 1) / 2  # ranks i+1..j
        rank_sum += avg * sum(1 for k in range(i, j) if allv[k][1])
        i = j
    return (rank_sum - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))


def boot(rows, key, stat, draws=2000, seed=0):
    """95% interval of stat(rows) resampling whole clusters (rows sharing key(row))."""
    by = defaultdict(list)
    for r in rows:
        by[key(r)].append(r)
    ks = sorted(by)
    rng = random.Random(seed)
    out = []
    for _ in range(draws):
        pick = [r for _ in ks for r in by[rng.choice(ks)]]
        v = stat(pick)
        if v is not None:
            out.append(v)
    out.sort()
    if not out:
        return None
    return [round(out[int(0.025 * len(out))], 3), round(out[int(0.975 * len(out)) - 1], 3)]


def summarise(rows, key):
    """rows: dicts with p (Jev P(yes)) and y (1 = contradiction)."""
    pos = [r["p"] for r in rows if r["y"]]
    neg = [r["p"] for r in rows if not r["y"]]
    caught = sum(p >= CUT for p in pos)
    flags = sum(p >= CUT for p in neg)
    a = auc(pos, neg)
    return {
        "n": len(rows),
        "contradictions": len(pos),
        "caught": caught,
        "not_contradictions": len(neg),
        "false_flags": flags,
        "accuracy": round((caught + len(neg) - flags) / len(rows), 3) if rows else None,
        "auc": None if a is None else round(a, 3),
        "auc_95": boot(
            rows,
            key,
            lambda rs: auc([r["p"] for r in rs if r["y"]], [r["p"] for r in rs if not r["y"]]),
        ),
        "mean_p_contradiction": round(sum(pos) / len(pos), 3) if pos else None,
        "mean_p_true": round(sum(neg) / len(neg), 3) if neg else None,
    }


def scripted():
    items = [json.loads(x) for x in (HERE / "items.jsonl").read_text().splitlines()]
    import hashlib

    blob = json.loads((HERE / "jev_scores.json").read_text())  # from `run_jev.py export`
    items_sha = hashlib.sha256((HERE / "items.jsonl").read_bytes()).hexdigest()
    man = json.loads((HERE / "manifest.json").read_text())
    if (
        not (blob.get("items_sha256") == items_sha == man["items_sha256"])
        or blob.get("requests_sha256") != man["requests_sha256"]
    ):
        raise SystemExit("jev_scores.json was exported for a different items.jsonl; rerun Jev")
    jev = blob["p_yes"]
    rows, missing = [], []
    for m in items:
        if m["id"] not in jev:
            missing.append(m["id"])
            continue
        rows.append({**m, "p": jev[m["id"]], "y": m["label"] == "yes"})
    return rows, missing


def real():
    sys.path.insert(0, str(TYPES_DIR))
    import analyse as T  # the statement-types analysis: labels, Jev scores, task map

    a, b = T.labels()
    jev = T.jev_scores()
    task = T.task_of()
    st = T.jsonl(TYPES_DIR / "results/statement_types.jsonl")
    rows = []
    for s in st:
        if s["type"] != "computation":
            continue
        i = s["id"]
        if a.get(i) == b.get(i) and a.get(i) in ("yes", "no") and i in jev:
            rows.append(
                {
                    "id": i,
                    "subtypes": s["subtypes"],
                    "p": jev[i],
                    "y": a[i] == "yes",
                    "task": task[i],
                }
            )
    return rows


def main():
    rows, missing = scripted()
    out = {"cut": CUT, "missing_replies": missing, "scripted": {}, "real": {}}
    user = lambda r: r["user"]  # noqa: E731
    out["scripted"]["all"] = summarise(rows, user)
    for t in TYPES:
        out["scripted"][t] = summarise([r for r in rows if r["type"] == t], user)
    for d in ("airline", "retail"):
        out["scripted"][f"domain:{d}"] = summarise([r for r in rows if r["domain"] == d], user)
    out["scripted_templates"] = {
        k: summarise([r for r in rows if r["template"] == k], user)
        for k in sorted({r["template"] for r in rows})
    }
    out["scripted"]["computation_only"] = summarise(
        [r for r in rows if r["type"] != "lookup"], user
    )  # comparable with the real computation statements, which have no lookup controls
    out["groups_post_hoc"] = {
        "arithmetic": summarise([r for r in rows if r["template"] in ARITH], user),
        "one_comparison_or_rule": summarise(
            [r for r in rows if r["template"] not in ARITH | LOOK | LEAK], user
        ),
        "answer_in_record_or_call": summarise([r for r in rows if r["template"] in LEAK], user),
        "lookup_control": summarise([r for r in rows if r["template"] in LOOK], user),
    }
    rr = real()
    task = lambda r: r["task"]  # noqa: E731
    out["real"]["computation"] = summarise(rr, task)
    for t in TYPES[:-1]:
        out["real"][t] = summarise([r for r in rr if t in r["subtypes"]], task)
    # distinct statements (a statement can carry several subtypes)
    for name, group in (
        ("sum_or_difference", {"sum", "difference"}),
        ("date_or_chained", {"date", "chained"}),
    ):
        out["real"][name] = summarise([r for r in rr if group & set(r["subtypes"])], task)
    (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    print("missing", len(missing))
    for k, v in out["scripted"].items():
        print(
            "S",
            k,
            {
                x: v[x]
                for x in (
                    "n",
                    "caught",
                    "contradictions",
                    "false_flags",
                    "not_contradictions",
                    "accuracy",
                    "auc",
                    "auc_95",
                )
            },
        )
    for k, v in out["real"].items():
        print(
            "R",
            k,
            {
                x: v[x]
                for x in (
                    "n",
                    "caught",
                    "contradictions",
                    "false_flags",
                    "not_contradictions",
                    "accuracy",
                    "auc",
                    "auc_95",
                )
            },
        )
    print(Counter(r["type"] for r in rows))


if __name__ == "__main__":
    main()
