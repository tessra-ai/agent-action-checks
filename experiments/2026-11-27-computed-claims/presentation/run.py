"""Score the four presentation conditions with stock Jev (same client as the original run)."""

import sys
from importlib import util
from pathlib import Path

HERE = Path(__file__).resolve().parent
M1 = HERE.parents[1] / "2026-11-18-rely1-m1"
spec = util.spec_from_file_location("sm", M1 / "stock_models.py")
sm = util.module_from_spec(spec)
sys.modules["sm"] = sm
spec.loader.exec_module(sm)

if __name__ == "__main__":
    if sys.argv[1:]:
        raise SystemExit("usage: python run.py  (paid: runs all four conditions)")
    for k in ("a1", "b", "c", "d"):
        sm.run(
            k,
            sm.JEV_URL,
            sm.JEV_MODEL,
            "TYPESAFE_API_KEY",
            HERE / f"requests_{k}.jsonl",
            HERE / "runs",
        )
