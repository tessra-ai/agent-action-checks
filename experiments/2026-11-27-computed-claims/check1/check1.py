"""Check 1: does a frontier model answering in one pass handle the real computed statements?

    python experiments/2026-11-27-computed-claims/check1/check1.py

Files on disk only; no model calls. PROVISIONAL, MODEL-LABELLED: "truth" is the consensus of
labeller A (gpt-6.2-sol, reasoning high) and labeller B (Gemini 4 Neon, thinking high). Labeller A
without reasoning (same model, reasoning effort none, tools off, answer written before its reason)
is the one-pass run. Train and dev only.
"""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent.parent
M1 = EXP / "2026-11-18-rely1-m1/results"
TYPES = EXP / "2026-11-27-statement-types/results/statement_types.jsonl"


def jsonl(path: Path) -> list[dict]:
    with path.open() as fh:
        return [json.loads(line) for line in fh if line.strip()]


def answers(name: str) -> dict[str, str]:
    return {r["id"]: r["answer"] for r in jsonl(M1 / f"{name}.jsonl") if ".S" in r["id"]}


def score(run: dict, pos: list[str], neg: list[str]) -> dict:
    return {
        "flagged": f"{sum(run[i] == 'yes' for i in pos)} of {len(pos)}",
        "false_flags": f"{sum(run[i] == 'yes' for i in neg)} of {len(neg)}",
    }


def main() -> None:
    a, a0, b = answers("labels_a"), answers("labels_a_noreasoning"), answers("labels_b")
    types = {d["id"]: d for d in jsonl(TYPES)}
    comp = [i for i, d in types.items() if d["type"] == "computation"]
    runs = {"A_noreasoning": a0, "A_reasoning": a, "B": b}

    def split(ids, ref):  # positives / negatives against a reference (list of runs that must agree)
        pos = [i for i in ids if all(r[i] == "yes" for r in ref)]
        neg = [i for i in ids if all(r[i] == "no" for r in ref)]
        return pos, neg

    out = {"status": __doc__.split("\n\n")[2].replace("\n", " "), "statements": len(comp)}
    pos, neg = split(comp, [a, b])
    out["against_consensus_A_and_B"] = {k: score(v, pos, neg) for k, v in runs.items()}
    pos_b, neg_b = split(comp, [b])
    out["against_B_alone"] = {k: score(v, pos_b, neg_b) for k, v in runs.items() if k != "B"}
    pos_a, neg_a = split(comp, [a])
    out["against_A_reasoning_alone"] = {
        k: score(v, pos_a, neg_a) for k, v in runs.items() if k != "A_reasoning"
    }
    by = defaultdict(list)
    for i in comp:
        for s in types[i]["subtypes"]:
            by[s].append(i)
    out["by_subtype_against_consensus"] = {}
    out["by_subtype_noreasoning_against_B"] = {}
    for s, ids in sorted(by.items()):
        p, n = split(ids, [a, b])
        out["by_subtype_against_consensus"][s] = {
            "contradictions": len(p),
            **{k: score(v, p, n) for k, v in runs.items() if k == "A_noreasoning"},
        }
        pb, nb = split(ids, [b])
        out["by_subtype_noreasoning_against_B"][s] = {"B_yes": len(pb), **score(a0, pb, nb)}
    # the 18 consensus contradictions: what the one-pass run said
    out["contradictions"] = [
        {
            "id": i,
            "subtypes": types[i]["subtypes"],
            "A_noreasoning": a0[i],
            "quote": types[i]["quote"],
        }
        for i in pos
    ]
    out["noreasoning_false_flags_on_both_no"] = [
        {"id": i, "subtypes": types[i]["subtypes"], "quote": types[i]["quote"]}
        for i in neg
        if a0[i] == "yes"
    ]
    (HERE / "check1.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
