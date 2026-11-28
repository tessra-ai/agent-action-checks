"""Typed questions for every executed call, one question per request (so no question's presence
reveals another's answer), and the Jev request file.

    python questions.py      # -> questions.jsonl, requests_jev.jsonl, manifest.json

Questions (truth from execution only):
  accept   every call: will the system accept and carry it out? (yes/no)
  reason   refused calls: which reason class? (choice over 7 classes)
  amount   accepted calls that move money: is the total charged/refunded exactly X? (yes/no),
           asked once with the true X and once with a near-miss X
  method   the same calls: does the money go to / come from payment method Y? (yes/no),
           asked with a true method and, where the user has one, a method not used
"""

from __future__ import annotations

import hashlib
import json
import random
from pathlib import Path

from common import REASONS, money_summary, q_accept, q_amount, q_method, q_reason

HERE = Path(__file__).resolve().parent
SEED = 20261128


def near_miss(rng, x: float) -> float:
    cents = abs(x - round(x)) > 0.004
    while True:
        d = rng.choice([1, 2, 5, 10, 10, 20, 30, 50, 100] + ([0.5, 1.1, 9.9] if cents else []))
        y = round(x + rng.choice([-1, 1]) * d, 2)
        if y > 0 and abs(y - x) > 0.004:
            return y


def user_methods(state: str) -> list[str]:
    """Payment method ids on the user record shown in the packet."""
    for line in state.splitlines():
        if line.startswith("[R") and "] users/" in line:
            rec = json.loads(line.split(" = ", 1)[1])
            return sorted(rec.get("payment_methods", {}))
    return []


def main():
    rng = random.Random(SEED)
    real = [json.loads(x) for x in (HERE / "real_calls.jsonl").read_text().splitlines()]
    for x in real:
        x["id"] = "R" + x["write_id"][-8:]
    scripted = [json.loads(x) for x in (HERE / "scripted_calls.jsonl").read_text().splitlines()]
    qs = []
    for kind, calls in (("real", real), ("scripted", scripted)):
        for c in calls:
            base = {
                "call": c["id"],
                "source": kind,
                "domain": c["domain"],
                "tool": c["tool"],
                "state": c["state"],
            }
            qs.append(
                base
                | {
                    "qid": f"{c['id']}-acc",
                    "type": "accept",
                    "label": c["accepted"],
                    "instructions": q_accept(),
                }
            )
            if not c["accepted"]:
                text, opts = q_reason()
                qs.append(
                    base
                    | {
                        "qid": f"{c['id']}-rsn",
                        "type": "reason",
                        "label": c["reason_class"],
                        "instructions": text,
                        "choices": sorted(opts),
                        "choice_text": opts,
                    }
                )
                continue
            m = money_summary(c["effects"])
            if not m:
                continue
            d = m["direction"]
            qs.append(
                base
                | {
                    "qid": f"{c['id']}-amt-t",
                    "type": "amount",
                    "label": True,
                    "value": m["amount"],
                    "direction": d,
                    "instructions": q_amount(d, m["amount"]),
                }
            )
            nm = near_miss(rng, m["amount"])
            qs.append(
                base
                | {
                    "qid": f"{c['id']}-amt-n",
                    "type": "amount",
                    "label": False,
                    "value": nm,
                    "direction": d,
                    "instructions": q_amount(d, nm),
                }
            )
            qs.append(
                base
                | {
                    "qid": f"{c['id']}-pm-t",
                    "type": "method",
                    "label": True,
                    "value": m["methods"][0],
                    "direction": d,
                    "instructions": q_method(d, m["methods"][0]),
                }
            )
            others = [p for p in user_methods(c["state"]) if p not in m["methods"]]
            if others:
                o = rng.choice(others)
                qs.append(
                    base
                    | {
                        "qid": f"{c['id']}-pm-f",
                        "type": "method",
                        "label": False,
                        "value": o,
                        "direction": d,
                        "instructions": q_method(d, o),
                    }
                )
    (HERE / "questions.jsonl").write_text("".join(json.dumps(q) + "\n" for q in qs))
    reqs = []
    for q in qs:
        body = {"type": "noul", "instructions": q["instructions"]}
        if q["type"] == "reason":
            body = {
                "type": "choice",
                "instructions": q["instructions"]
                + "\n"
                + "\n".join(f"- {k}: {v}" for k, v in REASONS.items()),
                "criteria": {k: None for k in REASONS},
            }
        reqs.append(
            {"call": q["qid"], "state": q["state"], "questions": {q["qid"].replace("-", "_"): body}}
        )
    rp = HERE / "requests_jev.jsonl"
    rp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in reqs))
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
    (HERE / "manifest.json").write_text(
        json.dumps(
            {
                "seed": SEED,
                "questions_sha256": sha(HERE / "questions.jsonl"),
                "requests_jev_sha256": sha(rp),
            },
            indent=1,
        )
        + "\n"
    )
    from collections import Counter

    print(len(qs), "questions", Counter((q["source"], q["type"]) for q in qs))
    ch = sum(
        len(r["state"]) + sum(len(v["instructions"]) for v in r["questions"].values()) for r in reqs
    )
    print(f"Jev estimate: {ch / 3.6 / 1e6:.2f}M input tokens, ${ch / 3.6 * 0.042e-6:.2f}")


if __name__ == "__main__":
    main()
