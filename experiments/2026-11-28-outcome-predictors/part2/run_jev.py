"""Score the questions with stock Jev, one question per request, then export compact answers.

    python run_jev.py          # paid: one Jev call per request; raw replies in runs/jev/
    python run_jev.py export   # check each reply against its request -> jev_scores.json

The export refuses a reply whose request hash does not match the current request file, or whose
answer ids differ from the request's questions. Yes/no answers are stored as P(yes); choice
answers as the top class (and the full probabilities).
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


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check_manifest() -> dict:
    man = json.loads((HERE / "manifest.json").read_text())
    if sha(HERE / "requests_jev.jsonl") != man["requests_jev_sha256"]:
        raise SystemExit("requests_jev.jsonl is not the one questions.py recorded")
    return man


def export() -> None:
    man = check_manifest()
    answers, probs = {}, {}
    for line in (HERE / "requests_jev.jsonl").read_text().splitlines():
        x = json.loads(line)
        body = {"model": sm.JEV_MODEL, "state": x["state"], "questions": x["questions"]}
        digest = hashlib.sha256(
            json.dumps({"url": sm.JEV_URL, "body": body}, sort_keys=True).encode()
        ).hexdigest()
        d = json.loads((HERE / "runs/jev" / f"{x['call']}.json").read_text())
        got = d["response"]["answers"]
        if d["request_sha256"] != digest or set(got) != set(x["questions"]):
            raise SystemExit(f"{x['call']}: reply does not answer this request")
        (k, a), = got.items()
        if a["type"] == "noul":
            answers[x["call"]] = a["noul"]
        else:
            pr = a["probabilities"]
            answers[x["call"]] = max(pr, key=pr.get)
            probs[x["call"]] = pr
    out = {"model": sm.JEV_MODEL, "requests_jev_sha256": man["requests_jev_sha256"],
           "answers": answers, "choice_probabilities": probs}
    (HERE / "jev_scores.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
    print(len(answers), "answers exported")


if __name__ == "__main__":
    if sys.argv[1:] == ["export"]:
        export()
    elif sys.argv[1:]:
        raise SystemExit("usage: python run_jev.py [export]  (no argument = paid Jev run)")
    else:
        check_manifest()  # before any paid call
        sm.run("jev", sm.JEV_URL, sm.JEV_MODEL, "TYPESAFE_API_KEY", HERE / "requests_jev.jsonl",
               HERE / "runs")
