"""Merge the frontier model's batch answers into one file per reasoning setting.

    python merge_codex.py      # runs/codex_<effort>/answers/*.json -> codex_<effort>_answers.json

Refuses an answer for a question id not in questions.jsonl, a value of the wrong kind, or a
batch file recorded under another reasoning setting. Reports questions still unanswered.
"""

from __future__ import annotations

import json
from pathlib import Path

from common import REASONS

HERE = Path(__file__).resolve().parent


def main():
    qs = {json.loads(x)["qid"]: json.loads(x) for x in (HERE / "questions.jsonl").read_text()
          .splitlines()}
    for eff in ("low", "high"):
        d = HERE / "runs" / f"codex_{eff}" / "answers"
        if not d.exists():
            continue
        answers, model = {}, None
        for f in sorted(d.glob("b*.json")):
            b = json.loads(f.read_text())
            if b["reasoning_effort"] != eff:
                raise SystemExit(f"{f}: recorded as {b['reasoning_effort']}")
            model = model or b["model"]
            for qid, v in b["answers"].items():
                q = qs.get(qid)
                if q is None:
                    raise SystemExit(f"{f}: unknown question {qid}")
                ok = v in REASONS if q["type"] == "reason" else (
                    isinstance(v, (int, float)) and 0 <= v <= 1)
                if not ok:
                    raise SystemExit(f"{f}: bad answer {qid}={v!r}")
                if qid in answers:
                    raise SystemExit(f"{f}: {qid} answered twice")
                answers[qid] = v
        out = {"model": model, "reasoning_effort": eff, "answers": answers}
        (HERE / f"codex_{eff}_answers.json").write_text(
            json.dumps(out, separators=(",", ":")) + "\n")
        print(eff, len(answers), "answered,", len(qs) - len(answers), "unanswered")


if __name__ == "__main__":
    main()
