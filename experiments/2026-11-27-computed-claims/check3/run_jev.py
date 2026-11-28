"""Run stock Jev on the scripted requests with the same client as the real-statement run.

    python run_jev.py          # call Jev; raw replies go to runs/jev/ (git-ignored)
    python run_jev.py export   # check every reply against requests.jsonl, write jev_scores.json

The export refuses a reply whose request hash does not match the current request, so scores
from an earlier build can never be attached to a rebuilt set.
"""

import hashlib
import json
import sys
from importlib import util
from pathlib import Path

HERE = Path(__file__).resolve().parent
M1 = HERE.parents[1] / "2026-11-18-rely1-m1"
spec = util.spec_from_file_location("sm", M1 / "stock_models.py")
sm = util.module_from_spec(spec)
sys.modules["sm"] = sm
spec.loader.exec_module(sm)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_manifest() -> dict:
    man = json.loads((HERE / "manifest.json").read_text())
    if (sha(HERE / "items.jsonl"), sha(HERE / "requests.jsonl")) != (
        man["items_sha256"],
        man["requests_sha256"],
    ):
        raise SystemExit("items.jsonl and requests.jsonl are not the pair generate.py wrote")
    return man


def export() -> None:
    check_manifest()
    p = {}
    for line in (HERE / "requests.jsonl").read_text().splitlines():
        x = json.loads(line)
        body = {"model": sm.JEV_MODEL, "state": x["state"], "questions": x["questions"]}
        digest = hashlib.sha256(
            json.dumps({"url": sm.JEV_URL, "body": body}, sort_keys=True).encode()
        ).hexdigest()  # the same digest stock_models.run stores with each reply
        f = HERE / "runs/jev" / f"{x['call']}.json"
        d = json.loads(f.read_text())
        if d["request_sha256"] != digest:
            raise SystemExit(f"{f} answers a different request; rerun Jev")
        p[x["call"]] = d["response"]["answers"][f"{x['call']}_S1"]["noul"]
    out = {
        "model": sm.JEV_MODEL,
        "items_sha256": sha(HERE / "items.jsonl"),
        "requests_sha256": sha(HERE / "requests.jsonl"),
        "p_yes": p,
    }
    (HERE / "jev_scores.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
    print(len(p), "scores exported")


if __name__ == "__main__":
    if sys.argv[1:] == ["export"]:
        export()
    elif sys.argv[1:]:
        raise SystemExit("usage: python run_jev.py [export]  (no argument = paid Jev run)")
    else:
        check_manifest()  # before any paid call
        sm.run(
            "jev",
            sm.JEV_URL,
            sm.JEV_MODEL,
            "TYPESAFE_API_KEY",
            HERE / "requests.jsonl",
            HERE / "runs",
        )
