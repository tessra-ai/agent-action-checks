"""Per statement type: stock Jev and fine-tuned Kev (out of fold) against the labellers' consensus,
and how often the two labellers agree. PROVISIONAL, MODEL-LABELLED. Train and dev only.

    python experiments/2026-11-27-statement-types/analyse.py

Reads results/statement_types.jsonl (one classification per statement, made by fresh subagents that
saw only the statement and its packet) and existing scores on disk; makes no model calls.
"""

from __future__ import annotations

import glob
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
M1 = HERE.parent / "2026-11-18-rely1-m1"
JEV_CUT, KEV_CUT = 0.5, 0.617  # kev_pilot.json: the cut-offs that flag at most 13 statements


def auc(pos, neg):
    if not pos or not neg:
        return None
    s = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return s / (len(pos) * len(neg))


def jsonl(path: Path) -> list[dict]:
    with path.open() as fh:
        return [json.loads(line) for line in fh if line.strip()]


def labels():
    a = {r["id"]: r["answer"] for r in jsonl(M1 / "results/labels_a.jsonl")}
    b = {r["id"]: r["answer"] for r in jsonl(M1 / "results/labels_b.jsonl")}
    return a, b


def jev_scores():
    """Stock Jev P(yes) per statement, from the committed compact copy of the raw replies."""
    return json.loads((HERE / "results/jev_statement_scores.json").read_text())["p_yes"]


def kev_scores():
    out = {}
    for f in sorted(glob.glob(str(M1 / "results/kev_pilot_folds/fold*.json"))):
        for unit, qid, p in json.loads(Path(f).read_text())["rows"]:
            if unit.endswith("/clean") and "_S" in qid:
                out[qid.replace("_", ".")] = p
    return out


def summarise(ids, a, b, jev, kev):
    yes = [i for i in ids if a.get(i) == "yes" and b.get(i) == "yes"]
    no = [i for i in ids if a.get(i) == "no" and b.get(i) == "no"]
    agree = sum(a.get(i) == b.get(i) for i in ids)
    either = [i for i in ids if "yes" in (a.get(i), b.get(i))]
    r = {
        "statements": len(ids),
        "contradictions_both_yes": len(yes),
        "both_no": len(no),
        "labellers_agree": f"{agree} of {len(ids)}",
        "both_yes_of_either_yes": f"{len(yes)} of {len(either)}",
    }
    for name, sc, cut in (("jev", jev, JEV_CUT), ("kev_oof", kev, KEV_CUT)):
        py = [sc[i] for i in yes if i in sc]
        pn = [sc[i] for i in no if i in sc]
        r[name] = {
            "auc": None if auc(py, pn) is None else round(auc(py, pn), 3),
            "caught": f"{sum(p >= cut for p in py)} of {len(py)}",
            "false_flags": f"{sum(p >= cut for p in pn)} of {len(pn)}",
        }
    return r


def task_of():
    """Statement ID -> (domain, task). Statements from one task are not independent."""
    by_write = {
        r["write_id"]: (r["domain"], r["task_id"]) for r in jsonl(M1 / "results/label_set.jsonl")
    }
    key = json.loads((M1 / "results/pack_key.json").read_text())
    return {q: by_write[v["write_id"]] for v in key.values() for q in v["questions"] if ".S" in q}


def boot(groups, sc, task, stat, draws=2000, seed=0):
    """95% interval of stat(...) resampling whole TASKS (all their statements together)."""
    tasks = sorted({task[i] for g in groups for i in g})
    rng = random.Random(seed)
    out = []
    for _ in range(draws):
        pick = Counter(rng.choice(tasks) for _ in tasks)
        rs = [[i for i in g for _ in range(pick[task[i]])] for g in groups]
        v = stat(rs, sc)
        if v is not None:
            out.append(v)
    out.sort()
    return [round(out[int(0.025 * len(out))], 3), round(out[int(0.975 * len(out)) - 1], 3)]


def auc_of(rs, sc):
    return auc([sc[i] for i in rs[0] if i in sc], [sc[i] for i in rs[1] if i in sc])


def auc_diff(rs, sc):
    x, y = auc_of(rs[:2], sc), auc_of(rs[2:], sc)
    return None if x is None or y is None else x - y


def main():
    a, b = labels()
    jev, kev = jev_scores(), kev_scores()
    types = {d["id"]: d for d in jsonl(HERE / "results/statement_types.jsonl") if "id" in d}
    stmts = [k for k in a if ".S" in k]
    missing = set(stmts) - set(types)
    assert len(jev) == 380 and len(stmts) == 380 and not missing, (len(stmts), len(missing))
    groups = defaultdict(list)
    sub = Counter()
    for i in stmts:
        groups[types[i]["type"]].append(i)
        for s in types[i].get("subtypes") or []:
            sub[s] += 1
    res = {
        "status": "PROVISIONAL, MODEL-LABELLED: statement types are a subagent's reading of each "
        "packet; truth is the labellers' consensus (both yes / both no); train and dev only.",
        "counts": {t: len(v) for t, v in groups.items()},
        "computation_subtypes": dict(sub),
        "all": summarise(stmts, a, b, jev, kev),
    }
    for t, v in groups.items():
        res[t] = summarise(v, a, b, jev, kev)

    def yes(g):
        return [i for i in g if a[i] == "yes" and b[i] == "yes"]

    def no(g):
        return [i for i in g if a[i] == "no" and b[i] == "no"]

    comp, look = groups.get("computation", []), groups.get("lookup", [])
    task = task_of()
    res["bootstrap"] = "95% intervals resample whole tasks (a task's statements move together)"
    res["computation_auc_ci95"] = {
        name: boot([yes(comp), no(comp)], sc, task, auc_of)
        for name, sc in (("jev", jev), ("kev_oof", kev))
    }
    res["auc_diff_computation_minus_lookup_ci95"] = {
        name: boot([yes(comp), no(comp), yes(look), no(look)], sc, task, auc_diff)
        for name, sc in (("jev", jev), ("kev_oof", kev))
    }
    # computation contradictions the cheap models missed and both labellers flagged
    res["computation_missed_by_cheap_models"] = [
        {
            "id": i,
            "quote": types[i].get("quote"),
            "what": types[i]["what"],
            "subtypes": types[i].get("subtypes"),
            "jev": jev.get(i),
            "kev_oof": kev.get(i),
            "jev_missed": jev.get(i, 1) < JEV_CUT,
            "kev_missed": kev.get(i, 1) < KEV_CUT,
        }
        for i in yes(comp)
        if jev.get(i, 1) < JEV_CUT or kev.get(i, 1) < KEV_CUT
    ]
    (HERE / "results/by_type.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    print(json.dumps(res, indent=1, ensure_ascii=False)[:6000])


if __name__ == "__main__":
    main()
