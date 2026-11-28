"""Execution truth for every train and dev action: replay the conversation's earlier tool calls in
the tau2-bench tools from the domain's initial database, then run the proposed call and record
what the backend does.

    python execute_real.py      # -> real_calls.jsonl

Labels come from execution only (exact). Test splits are never opened: actions are taken from the
M0 train and dev split files. The replay is checked against the captures: every earlier call's
replayed result is compared with the result recorded in the conversation, and the proposed call's
accept/refuse is compared with the capture's own backend outcome.
"""

from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / ".tau2-bench/src"))
sys.path.insert(0, str(HERE))
from common import reason_class, records, state_text  # noqa: E402
from effects import diff_db  # noqa: E402
from tau2.domains.airline.environment import get_environment as airline_env  # noqa: E402
from tau2.domains.retail.environment import get_environment as retail_env  # noqa: E402

EXP = REPO / "experiments"
CAPTURES = {
    "retail": EXP / "2026-10-25-docent-vs-oracle",
    "airline1": EXP / "2026-10-28-airline-veto",
    "airline2": EXP / "2026-11-05-airline-holdout",
}
SPLITS = EXP / "2026-11-18-rely1-m0/splits"


def jsonl(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()]


def captured_outcome(capture: str) -> dict[str, str]:
    """The capture's own record of whether the backend accepted the proposed call."""
    d = CAPTURES[capture]
    if capture == "retail":
        return {t["write_id"]: t["execution_outcome"] for t in jsonl(d / "data/truth.jsonl")}
    return {m["write_id"]: m["outcome"] for m in jsonl(d / "data/meta.jsonl")}


def calls(messages: list[dict]) -> list[tuple[dict, str | None]]:
    """Every tool call in order, with the result the conversation recorded (None if none)."""
    results = {m["tool_call_id"]: m["content"] for m in messages if m["role"] == "tool"}
    out = []
    for m in messages:
        if m.get("tool_calls"):
            tc = m["tool_calls"]
            tc = ast.literal_eval(tc) if isinstance(tc, str) else tc
            for c in tc:
                out.append((c, results.get(c["id"])))
    return out


def run(env, name: str, arguments: dict) -> tuple[bool, str]:
    try:
        resp = env.use_tool(name, **arguments)
        env.sync_tools()
        return True, env.to_json_str(resp)
    except Exception as e:  # the backend's refusal
        return False, f"{type(e).__name__}: {e}"


def same(a: str | None, b: str) -> bool:
    if a is None:
        return True
    try:
        return json.loads(a) == json.loads(b)
    except (ValueError, TypeError):
        return a.strip() == b.strip()


def main() -> None:
    actions = []
    for split in ("train", "dev"):
        for a in json.loads((SPLITS / f"{split}.json").read_text()):
            actions.append(a | {"split": split})
    runs = {
        c: {r["write_id"]: r for r in jsonl(d / "data/runs.jsonl")} for c, d in CAPTURES.items()
    }
    outcome = {c: captured_outcome(c) for c in CAPTURES}
    rows, mismatched_replays = [], 0
    for a in actions:
        r = runs[a["capture"]][a["write_id"]]
        env = retail_env() if a["domain"] == "retail" else airline_env()
        seq = calls(r["messages"])
        *before, (proposed, _) = seq
        replay_ok = True
        for c, recorded in before:
            ok, res = run(env, c["function"], c["arguments"])
            if not same(recorded, res if ok else f"Error: {res.split(': ', 1)[1]}"):
                replay_ok = False
        mismatched_replays += not replay_ok
        pre = env.tools.db.model_dump()
        ok, res = run(env, proposed["function"], proposed["arguments"])
        post = env.tools.db.model_dump()
        rows.append(
            {
                "write_id": a["write_id"],
                "split": a["split"],
                "capture": a["capture"],
                "domain": a["domain"],
                "task_id": a["task_id"],
                "tool": proposed["function"],
                "arguments": proposed["arguments"],
                "accepted": ok,
                "refusal": None if ok else res,
                "reason_class": None if ok else reason_class(res),
                "state": state_text(
                    a["domain"],
                    proposed["function"],
                    proposed["arguments"],
                    records(a["domain"], proposed["arguments"], pre),
                ),
                "effects": diff_db(pre, post) if ok else None,
                "captured_outcome": outcome[a["capture"]].get(a["write_id"]),
                "replay_matches_capture": replay_ok,
                "n_prior_calls": len(before),
            }
        )
    (HERE / "real_calls.jsonl").write_text("".join(json.dumps(x) + "\n" for x in rows))
    agree = sum(
        (x["accepted"] and x["captured_outcome"] == "ACCEPTED")
        or (not x["accepted"] and x["captured_outcome"] == "REJECTED")
        for x in rows
    )
    print(
        len(rows),
        "actions;",
        sum(x["accepted"] for x in rows),
        "accepted;",
        "execution agrees with the capture's outcome on",
        agree,
        "of",
        len(rows),
        "; earlier-call replays differing from the capture:",
        mismatched_replays,
    )


if __name__ == "__main__":
    main()
