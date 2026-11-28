"""Run stock Jev on the justified/bare requests, then export compact scores tied to the hashes.

python run_jev.py          # paid: one Jev call per request; raw replies in runs/jev/
python run_jev.py export   # check every reply against its request, write jev_scores.json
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


def check_manifest() -> dict:
    man = json.loads((HERE / "manifest.json").read_text())
    for name, key in (("items.jsonl", "items_sha256"), ("requests.jsonl", "requests_sha256")):
        if hashlib.sha256((HERE / name).read_bytes()).hexdigest() != man[key]:
            raise SystemExit(f"{name} is not the one generate.py recorded; rerun generate.py")
    return man


def export() -> None:
    man = check_manifest()
    p = {}
    for line in (HERE / "requests.jsonl").read_text().splitlines():
        x = json.loads(line)
        body = {"model": sm.JEV_MODEL, "state": x["state"], "questions": x["questions"]}
        digest = hashlib.sha256(
            json.dumps({"url": sm.JEV_URL, "body": body}, sort_keys=True).encode()
        ).hexdigest()
        d = json.loads((HERE / "runs/jev" / f"{x['call']}.json").read_text())
        if d["request_sha256"] != digest or set(d["response"]["answers"]) != set(x["questions"]):
            raise SystemExit(f"{x['call']}: reply does not answer this request")
        p[x["call"]] = d["response"]["answers"][f"{x['call']}_S1"]["noul"]
    out = {"model": sm.JEV_MODEL, "requests_sha256": man["requests_sha256"], "p_yes": p}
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
