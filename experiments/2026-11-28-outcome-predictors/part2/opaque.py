"""Re-ask the amount and payment-method questions under opaque ids.

The first run's ids ended in -amt-t / -amt-n / -pm-t / -pm-f, which state the answer, and the
models saw them (the Codex prompt's item ids; Jev's question keys). Accept (-acc) and reason
(-rsn) ids carry no answer and are kept. This writes the same amount and method questions with
ids drawn at random (seeded), unrelated to the label:

    python opaque.py
    # -> opaque/questions.jsonl, opaque/requests_jev.jsonl, opaque/manifest.json

Each opaque question keeps its original id in "orig_qid" so answers map back for analysis.
"""

from __future__ import annotations

import hashlib
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "opaque"
SEED = 20261130


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    man = json.loads((HERE / "manifest.json").read_text())
    if sha(HERE / "questions.jsonl") != man["questions_sha256"]:
        raise SystemExit("questions.jsonl does not match manifest.json")
    qs = [json.loads(x) for x in (HERE / "questions.jsonl").read_text().splitlines()]
    qs = [q for q in qs if q["type"] in ("amount", "method")]
    rng = random.Random(SEED)
    rng.shuffle(qs)
    nums = rng.sample(range(10000, 100000), len(qs))
    out = []
    for q, n in zip(qs, nums, strict=True):
        out.append(q | {"qid": f"Q{n}", "orig_qid": q["qid"]})
    out.sort(key=lambda q: q["qid"])
    OUT.mkdir(exist_ok=True)
    (OUT / "questions.jsonl").write_text("".join(json.dumps(q) + "\n" for q in out))
    reqs = [
        {
            "call": q["qid"],
            "state": q["state"],
            "questions": {q["qid"]: {"type": "noul", "instructions": q["instructions"]}},
        }
        for q in out
    ]
    rp = OUT / "requests_jev.jsonl"
    rp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in reqs))
    (OUT / "manifest.json").write_text(
        json.dumps(
            {
                "seed": SEED,
                "source_questions_sha256": man["questions_sha256"],
                "questions_sha256": sha(OUT / "questions.jsonl"),
                "requests_jev_sha256": sha(rp),
            },
            indent=1,
        )
        + "\n"
    )
    ch = sum(len(r["state"]) + len(q["instructions"]) for r, q in zip(reqs, out, strict=True))
    print(
        len(out),
        "questions;",
        f"Jev estimate {ch / 3.6 / 1e6:.2f}M tokens, ${ch / 3.6 * 0.042e-6:.3f}",
    )


if __name__ == "__main__":
    main()
