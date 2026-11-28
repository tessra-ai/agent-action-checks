"""Part 2 tables: how well stock Jev and the frontier model predict what a call will do.

    python analyse.py      # -> results.json

Labels are exact: they come from executing each call in the tau2 tools. Yes/no answers are read
at p >= 0.5; AUC uses the probabilities. Reason answers: Jev's top class, the frontier model's
stated class. Groups with fewer than 5 cases are marked too small to read.
"""

from __future__ import annotations

import hashlib
import json
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODELS = ("jev", "codex_low", "codex_high")


def auc(pos, neg):
    if not pos or not neg:
        return None
    w = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return round(w / (len(pos) * len(neg)), 3)


def load():
    man = json.loads((HERE / "manifest.json").read_text())
    qpath = HERE / "questions.jsonl"
    if hashlib.sha256(qpath.read_bytes()).hexdigest() != man["questions_sha256"]:
        raise SystemExit("questions.jsonl does not match manifest.json")
    qs = {json.loads(x)["qid"]: json.loads(x) for x in qpath.read_text().splitlines()}
    pred = {m: {} for m in MODELS}
    jp = HERE / "jev_scores.json"
    if jp.exists():
        j = json.loads(jp.read_text())
        if j["requests_jev_sha256"] != man["requests_jev_sha256"]:
            raise SystemExit("jev_scores.json is for other requests")
        pred["jev"] = j["answers"]
    for m in ("codex_low", "codex_high"):
        p = HERE / f"{m}_answers.json"
        if p.exists():
            pred[m] = json.loads(p.read_text())["answers"]
    return qs, pred


def yn(rows, pred):
    """Accuracy and AUC for yes/no questions; rows are questions with a prediction."""
    rows = [q for q in rows if q["qid"] in pred]
    if not rows:
        return None
    pos = [pred[q["qid"]] for q in rows if q["label"]]
    neg = [pred[q["qid"]] for q in rows if not q["label"]]
    right = sum((pred[q["qid"]] >= 0.5) == bool(q["label"]) for q in rows)
    return {
        "n": len(rows),
        "yes": len(pos),
        "no": len(neg),
        "correct": right,
        "accuracy": round(right / len(rows), 3),
        "auc": auc(pos, neg),
        "small": len(rows) < 5,
    }


def main():
    qs, pred = load()
    res = {"labels": "exact (execution in the tau2 tools)", "models": {}}
    for m in MODELS:
        P = pred[m]
        if not P:
            continue
        out = {}
        for src in ("real", "scripted", "all"):
            sel = [q for q in qs.values() if src == "all" or q["source"] == src]
            o = {}
            for t in ("accept", "amount", "method"):
                o[t] = yn([q for q in sel if q["type"] == t], P)
            # reason: accuracy, and by true class
            rs = [q for q in sel if q["type"] == "reason" and q["qid"] in P]
            by = defaultdict(lambda: [0, 0])
            for q in rs:
                by[q["label"]][1] += 1
                by[q["label"]][0] += P[q["qid"]] == q["label"]
            o["reason"] = {
                "n": len(rs),
                "correct": sum(v[0] for v in by.values()),
                "by_class": {
                    k: {"correct": v[0], "n": v[1], "small": v[1] < 5}
                    for k, v in sorted(by.items())
                },
            }
            # the accept question on refused calls, by refusal reason: refusals predicted
            acc_by = defaultdict(lambda: [0, 0])
            calls_reason = {q["call"]: q["label"] for q in sel if q["type"] == "reason"}
            for q in sel:
                if q["type"] != "accept" or q["qid"] not in P or q["label"]:
                    continue
                c = calls_reason.get(q["call"])
                acc_by[c][1] += 1
                acc_by[c][0] += P[q["qid"]] < 0.5
            o["refusals_predicted_by_reason"] = {
                k: {"predicted_refused": v[0], "n": v[1], "small": v[1] < 5}
                for k, v in sorted(acc_by.items())
            }
            # accepted calls wrongly predicted refused, by tool
            fr = defaultdict(lambda: [0, 0])
            for q in sel:
                if q["type"] == "accept" and q["label"] and q["qid"] in P:
                    fr[q["tool"]][1] += 1
                    fr[q["tool"]][0] += P[q["qid"]] < 0.5
            o["accepted_predicted_refused_by_tool"] = {
                k: {"wrong": v[0], "n": v[1], "small": v[1] < 5} for k, v in sorted(fr.items())
            }
            out[src] = o
        res["models"][m] = out
    (HERE / "results.json").write_text(json.dumps(res, indent=1) + "\n")
    for m, o in res["models"].items():
        for src in ("real", "scripted"):
            x = o[src]
            print(
                m,
                src,
                {
                    t: (x[t]["correct"], x[t]["n"], x[t]["auc"]) if x[t] else None
                    for t in ("accept", "amount", "method")
                },
                "reason",
                x["reason"]["correct"],
                "/",
                x["reason"]["n"],
            )


if __name__ == "__main__":
    main()
