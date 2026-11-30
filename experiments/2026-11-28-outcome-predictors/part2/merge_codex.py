"""Merge the frontier model's batch answers into one file per reasoning setting and question set.

    python merge_codex.py
      runs/codex_<effort>/answers/*.json        -> codex_<effort>_answers.json
      runs/opaque_codex_<effort>/answers/*.json -> opaque/codex_<effort>_answers.json
        (opaque answers are stored under the original question id, via orig_qid)

Refuses an answer for an unknown question id, a value of the wrong kind, a question answered
twice, or a batch file recorded under another reasoning setting. Reports questions unanswered.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from common import REASONS
from run_codex import batches, prompt

HERE = Path(__file__).resolve().parent


def merge(qfile: Path, run_dir: Path, eff: str, out_path: Path) -> None:
    if qfile.parent.name == "opaque":
        om = json.loads((qfile.parent / "manifest.json").read_text())
        main = json.loads((HERE / "manifest.json").read_text())
        if (
            hashlib.sha256(qfile.read_bytes()).hexdigest() != om["questions_sha256"]
            or om["source_questions_sha256"] != main["questions_sha256"]
        ):
            raise SystemExit("opaque questions do not match their manifest or the main questions")
    qlist = [json.loads(x) for x in qfile.read_text().splitlines()]
    qs = {q["qid"]: q for q in qlist}
    d = run_dir / "answers"
    if not d.exists():
        return
    current = batches(qlist)  # the prompts the current questions would produce
    answers, model = {}, None
    for f in sorted(d.glob("b*.json")):
        b = json.loads(f.read_text())
        pf = run_dir / "pack" / f"{f.stem}.txt"
        i = int(f.stem[1:])
        now = prompt(current[i]) if i < len(current) else None
        if (
            not pf.exists()
            or pf.read_text() != now
            or set(b["answers"]) != {q["qid"] for q in current[i]}
        ):
            raise SystemExit(f"{f}: not answered for the prompt the current questions give")
        if "prompt_sha256" in b and hashlib.sha256(now.encode()).hexdigest() != b["prompt_sha256"]:
            raise SystemExit(f"{f}: answers were given to a different prompt")
        if b["reasoning_effort"] != eff:
            raise SystemExit(f"{f}: recorded as {b['reasoning_effort']}")
        model = model or b["model"]
        if b["model"] != model:
            raise SystemExit(f"{f}: model {b['model']} differs from earlier batches ({model})")
        for qid, v in b["answers"].items():
            q = qs.get(qid)
            if q is None:
                raise SystemExit(f"{f}: unknown question {qid}")
            ok = (
                v in REASONS
                if q["type"] == "reason"
                else (isinstance(v, (int, float)) and 0 <= v <= 1)
            )
            if not ok:
                raise SystemExit(f"{f}: bad answer {qid}={v!r}")
            key = q.get("orig_qid", qid)
            if key in answers:
                raise SystemExit(f"{f}: {qid} answered twice")
            answers[key] = v
    out = {
        "model": model,
        "reasoning_effort": eff,
        "questions_sha256": hashlib.sha256(qfile.read_bytes()).hexdigest(),
        "answers": answers,
    }
    out_path.write_text(json.dumps(out, separators=(",", ":")) + "\n")
    print(
        out_path.relative_to(HERE), len(answers), "answered,", len(qs) - len(answers), "unanswered"
    )


def main():
    for eff in ("low", "high"):
        merge(
            HERE / "questions.jsonl",
            HERE / "runs" / f"codex_{eff}",
            eff,
            HERE / f"codex_{eff}_answers.json",
        )
        if (HERE / "opaque/questions.jsonl").exists():
            merge(
                HERE / "opaque/questions.jsonl",
                HERE / "runs" / f"opaque_codex_{eff}",
                eff,
                HERE / "opaque" / f"codex_{eff}_answers.json",
            )


if __name__ == "__main__":
    main()
