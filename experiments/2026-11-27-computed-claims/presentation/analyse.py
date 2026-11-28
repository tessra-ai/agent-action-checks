"""Presentation test: catches and false flags per condition, and the named misses.

Statement score: (a) the original run's P(yes); a1, b: the single answer; c, d: the largest P(yes)
over the statement's claims (flagged if any claim is flagged). Cut-off p >= 0.5, as before.
Labels: the frontier labellers' consensus (provisional, model-labelled).
"""

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
TYPES = HERE.parents[1] / "2026-11-27-statement-types"
CUT = 0.5
COMPARE = ["P021.S3", "P058.S2", "P066.S3", "P165.S2", "P165.S3"]
ARITH = ["P013.S1", "P027.S3", "P159.S4"]


def auc(pos, neg):
    w = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return round(w / (len(pos) * len(neg)), 3)


def scores():
    orig = json.loads((TYPES / "results/jev_statement_scores.json").read_text())["p_yes"]
    out = {"a": {}, "a1": {}, "b": {}, "c": {}, "d": {}}
    claims = {}
    for k in ("a1", "b", "c", "d"):
        # every question that was asked must have exactly one answer, before any max is taken
        reqs = [json.loads(x) for x in (HERE / f"requests_{k}.jsonl").read_text().splitlines()]
        for x in reqs:  # each reply must answer this very request (same digest as the client)
            body = {"model": "jev-1.14.0", "state": x["state"], "questions": x["questions"]}
            digest = hashlib.sha256(
                json.dumps(
                    {"url": "https://api.typesafe.ai/v1", "body": body}, sort_keys=True
                ).encode()
            ).hexdigest()
            f = HERE / "runs" / k / f"{x['call']}.json"
            if not f.exists() or json.loads(f.read_text())["request_sha256"] != digest:
                raise SystemExit(f"{f} is missing or answers a different request; rerun run.py")
            if set(json.loads(f.read_text())["response"]["answers"]) != set(x["questions"]):
                raise SystemExit(f"{f}: answer IDs do not match its own request's questions")
        want = {q for x in reqs for q in x["questions"]}
        got = [
            q
            for f in (HERE / "runs" / k).glob("*.json")
            for q in json.loads(f.read_text())["response"]["answers"]
        ]
        if sorted(got) != sorted(want):
            raise SystemExit(f"{k}: {len(want - set(got))} answers missing, {len(got)} found")
        for f in sorted((HERE / "runs" / k).glob("*.json")):
            for qid, ans in json.loads(f.read_text())["response"]["answers"].items():
                parts = qid.split("_")
                sid = f"{parts[0]}.{parts[1]}"
                p = ans["noul"]
                out[k][sid] = max(out[k].get(sid, 0.0), p)
                if k in ("c", "d"):
                    claims.setdefault(k, {}).setdefault(sid, []).append(round(p, 2))
    sample = [json.loads(x) for x in (HERE / "sample.jsonl").read_text().splitlines()]
    out["a"] = {r["id"]: orig[r["id"]] for r in sample}
    return sample, out, claims


def main():
    sample, sc, claims = scores()
    yes = [r["id"] for r in sample if r["label"] == "yes"]
    no = [r["id"] for r in sample if r["label"] == "no"]
    res = {"cut": CUT, "conditions": {}, "named": {}, "claims": claims}
    for k, s in sc.items():
        assert set(s) == set(yes + no), (k, len(s))
        res["conditions"][k] = {
            "caught": sum(s[i] >= CUT for i in yes),
            "of": len(yes),
            "false_flags": sum(s[i] >= CUT for i in no),
            "of_no": len(no),
            "auc": auc([s[i] for i in yes], [s[i] for i in no]),
            "caught_compare": sum(s[i] >= CUT for i in COMPARE),
            "caught_arith": sum(s[i] >= CUT for i in ARITH),
            "caught_other10": sum(s[i] >= CUT for i in yes if i not in COMPARE + ARITH),
        }
    for i in COMPARE + ARITH:
        res["named"][i] = {k: round(sc[k][i], 2) for k in sc}
    (HERE / "scores.json").write_text(
        json.dumps({k: {i: round(v, 4) for i, v in s.items()} for k, s in sc.items()}, indent=1)
        + "\n"
    )
    (HERE / "results.json").write_text(json.dumps(res, indent=1) + "\n")
    for k, v in res["conditions"].items():
        print(k, v)
    for i, v in res["named"].items():
        print(i, v, claims.get("c", {}).get(i), claims.get("d", {}).get(i))


if __name__ == "__main__":
    main()
