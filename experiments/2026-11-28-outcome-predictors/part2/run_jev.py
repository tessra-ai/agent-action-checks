"""Score the questions with stock Jev, one question per request, then export compact answers.

    python run_jev.py          # paid: one Jev call per request; raw replies in runs/jev/
    python run_jev.py export   # check each reply against its request -> jev_scores.json
    python run_jev.py opaque          # paid: the amount and method questions under opaque ids
    python run_jev.py opaque export   # -> opaque/jev_scores.json, keyed by the original ids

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


def check_manifest(base: Path = HERE) -> dict:
    man = json.loads((base / "manifest.json").read_text())
    if sha(base / "requests_jev.jsonl") != man["requests_jev_sha256"]:
        raise SystemExit(f"{base / 'requests_jev.jsonl'} is not the one its manifest recorded")
    return man


def export(base: Path = HERE, runs: Path = HERE / "runs") -> None:
    man = check_manifest(base)
    orig = {}
    if base != HERE:  # opaque: map ids back, from the question file its manifest recorded
        if sha(base / "questions.jsonl") != man["questions_sha256"]:
            raise SystemExit(f"{base / 'questions.jsonl'} is not the one its manifest recorded")
        for x in (base / "questions.jsonl").read_text().splitlines():
            q = json.loads(x)
            orig[q["qid"]] = q["orig_qid"]
    answers, probs = {}, {}
    for line in (base / "requests_jev.jsonl").read_text().splitlines():
        x = json.loads(line)
        body = {"model": sm.JEV_MODEL, "state": x["state"], "questions": x["questions"]}
        digest = hashlib.sha256(
            json.dumps({"url": sm.JEV_URL, "body": body}, sort_keys=True).encode()
        ).hexdigest()
        d = json.loads((runs / "jev" / f"{x['call']}.json").read_text())
        got = d["response"]["answers"]
        if d["request_sha256"] != digest or set(got) != set(x["questions"]):
            raise SystemExit(f"{x['call']}: reply does not answer this request")
        ((_, a),) = got.items()
        if base != HERE and x["call"] not in orig:
            raise SystemExit(f"{x['call']}: no mapping to an original question")
        key = orig.get(x["call"], x["call"])
        if a["type"] == "noul":
            answers[key] = a["noul"]
        else:
            pr = a["probabilities"]
            answers[key] = max(pr, key=pr.get)
            probs[key] = pr
    out = {
        "model": sm.JEV_MODEL,
        "requests_jev_sha256": man["requests_jev_sha256"],
        "questions_sha256": man["questions_sha256"],
        "answers": answers,
        "choice_probabilities": probs,
    }
    (base / "jev_scores.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
    print(len(answers), "answers exported")


if __name__ == "__main__":
    if sys.argv[1:] == ["export"]:
        export()
    elif sys.argv[1:] == ["opaque", "export"]:
        export(HERE / "opaque", HERE / "runs_opaque")
    elif sys.argv[1:] == ["opaque"]:
        om = check_manifest(HERE / "opaque")  # before any paid call
        if om["source_questions_sha256"] != check_manifest()["questions_sha256"]:
            raise SystemExit("opaque/ was built from another questions.jsonl; rerun opaque.py")
        sm.run(
            "jev",
            sm.JEV_URL,
            sm.JEV_MODEL,
            "TYPESAFE_API_KEY",
            HERE / "opaque/requests_jev.jsonl",
            HERE / "runs_opaque",
        )
    elif sys.argv[1:]:
        raise SystemExit("usage: python run_jev.py [opaque] [export]  (no export = paid Jev run)")
    else:
        check_manifest()  # before any paid call
        sm.run(
            "jev",
            sm.JEV_URL,
            sm.JEV_MODEL,
            "TYPESAFE_API_KEY",
            HERE / "requests_jev.jsonl",
            HERE / "runs",
        )
