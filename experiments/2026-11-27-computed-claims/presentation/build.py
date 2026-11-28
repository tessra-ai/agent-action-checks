"""Build the Jev requests for the presentation test on real statements.

Prerequisite: the original Jev requests, ../../2026-11-18-rely1-m1/runs/stock_models/requests.jsonl
(git-ignored). Rebuild them with that experiment's `build_pack.py`, then `stock_models.py build`.

Conditions (every request holds exactly one question):
  a1  full packet, the statement as one question   (control: the original run asked several
                                                    statements per packet)
  b   cut ledger, the statement as one question
  c   full packet, one request per single claim    (flag if any claim is flagged)
  d   cut ledger, one request per single claim
(a) itself is the original run's scores, reused.

Ledger rule (fixed, written before scoring, never looks at labels or scores):
  1. Tokens = identifiers named in the quoted sentence (with its list lead-in) or in the proposed
     call's arguments: reservation IDs (any code that is a real tau2 reservation), order IDs,
     flight numbers, user IDs, payment-method IDs, 10-digit item/product IDs, dates (ISO, or
     "May 28" / "May 14th"), and airport codes.
  2. Keep a lookup if its arguments name a token. For a flight search (arguments only date,
     origin, destination), every argument value must be a token.
  3. Then keep get_user_details for every user_id that a kept record belongs to, and keep any
     lookup that a kept "(same as Lk)" entry points to.
  4. If nothing is kept, keep the full ledger (counted in the report).
  Known limit: a sentence that names no route (P159.S4, "The next fastest ... option is:") loses
  the flight searches it needs. The rule is kept as written, not tuned to that case.
"""

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
M1 = HERE.parents[1] / "2026-11-18-rely1-m1"
TAU = HERE.parents[2] / ".tau2-bench/data/tau2/domains"
RESERVATIONS = set(json.loads((TAU / "airline/db.json").read_text())["reservations"])
AIRPORTS = {
    f["origin"] for f in json.loads((TAU / "airline/db.json").read_text())["flights"].values()
}
MONTHS = {
    m: i
    for i, m in enumerate(
        [
            "January",
            "February",
            "March",
            "April",
            "May",
            "June",
            "July",
            "August",
            "September",
            "October",
            "November",
            "December",
        ],
        1,
    )
}
PATTERNS = [
    r"#W\d{7}",
    r"\bHAT\d{3}\b",
    r"\b[a-z]+_[a-z]+_\d{4}\b",
    r"\b(?:gift_card|credit_card|certificate|paypal)_\d+\b",
    r"\b\d{10}\b",
    r"\b2024-\d\d-\d\d\b",
]
HEAD = "# Evidence ledger (every lookup, in order)\n"
CUT_HEAD = (
    "# Evidence ledger (only the lookups this sentence refers to, in order; the others "
    "are left out)\n"
)


def tokens(text: str) -> set[str]:
    out = set()
    for p in PATTERNS:
        out |= set(re.findall(p, text))
    out |= {w for w in re.findall(r"\b[A-Z]{3}\b", text) if w in AIRPORTS}
    # reservation IDs: any 6-character code that is a real reservation (all-letter ones too)
    out |= {w for w in re.findall(r"\b[A-Z0-9]{6}\b", text) if w in RESERVATIONS}
    for m, d in re.findall(r"\b(" + "|".join(MONTHS) + r")\s+(\d{1,2})(?:st|nd|rd|th)?\b", text):
        out.add(f"2024-{MONTHS[m]:02d}-{int(d):02d}")
    return out


def parse_ledger(state: str):
    head, ledger = state.split(HEAD, 1)
    entries = []
    for line in ledger.rstrip("\n").split("\n"):
        g = re.match(r"\[L(\d+)\] (\w+) (\{.*?\}) -> (.*)$", line)
        if not g:
            raise SystemExit(f"unparsed ledger line: {line[:80]}")
        entries.append(
            {"n": int(g[1]), "tool": g[2], "args": json.loads(g[3]), "result": g[4], "line": line}
        )
    return head, entries


def cut(state: str, quote: str) -> tuple[str, int, int, bool]:
    head, entries = parse_ledger(state)
    action = head.split("# Proposed action\n", 1)[1].split("\n# Policy", 1)[0]
    args_line = re.search(r"^arguments: (.*)$", action, re.M)
    tok = tokens(quote + "\n" + (args_line[1] if args_line else ""))
    keep = set()
    for e in entries:
        vals = [str(v) for v in e["args"].values()]
        if e["tool"].startswith("search_") and set(e["args"]) <= {"date", "origin", "destination"}:
            if vals and all(v in tok for v in vals):
                keep.add(e["n"])
        elif any(v in tok for v in vals):
            keep.add(e["n"])
    users = set()
    for e in entries:
        if e["n"] in keep:
            users |= set(re.findall(r'"user_id":"([^"]+)"', e["result"]))
            ref = re.match(r"\(same as L(\d+)\)", e["result"])
            if ref:
                keep.add(int(ref[1]))
    for e in entries:
        if e["tool"] == "get_user_details" and e["args"].get("user_id") in users:
            keep.add(e["n"])
    fallback = not keep
    if fallback:
        keep = {e["n"] for e in entries}
    lines = [e["line"] for e in entries if e["n"] in keep]
    return (
        head + (HEAD if fallback else CUT_HEAD) + "\n".join(lines) + "\n",
        len(keep),
        len(entries),
        fallback,
    )


def main():
    src = M1 / "runs/stock_models/requests.jsonl"
    if not src.exists():
        raise SystemExit(f"{src} missing: run build_pack.py, then stock_models.py build, in {M1}")
    rq = {
        json.loads(x)["call"]: json.loads(x)
        for x in (M1 / "runs/stock_models/requests.jsonl").read_text().splitlines()
    }
    claims = json.loads((HERE / "claims.json").read_text())
    sample = [json.loads(x) for x in (HERE / "sample.jsonl").read_text().splitlines()]
    out = {k: [] for k in ("a1", "b", "c", "d")}
    meta = []
    for r in sample:
        pid, q = r["id"].split(".")
        x = rq[f"{pid}-S"]
        ins = x["questions"][f"{pid}_{q}"]["instructions"]
        wording, quote = ins.rsplit("follows.\n\n", 1)
        wording += "follows."
        full = x["state"]
        small, kept, total, fb = cut(full, quote)
        turn = re.match(r"\((T\d+)", quote)[1]
        sentence = quote.split(") ", 1)[1] if ") " in quote else quote
        cq = {}
        for k, c in enumerate(claims[r["id"]], 1):
            cquote = (
                f"({turn}; judge ONLY the single claim below. It was taken from the longer "
                f"sentence {sentence}, which is shown for context only; other parts of that "
                f"sentence are judged separately.) {json.dumps(c, ensure_ascii=False)}"
            )
            cq[f"{pid}_{q}_C{k}"] = {"type": "noul", "instructions": f"{wording}\n\n{cquote}"}
        one = {f"{pid}_{q}": {"type": "noul", "instructions": ins}}
        sid = r["id"].replace(".", "_")
        out["a1"].append({"call": f"a1-{sid}", "state": full, "questions": one})
        out["b"].append({"call": f"b-{sid}", "state": small, "questions": one})
        for qid, qv in cq.items():
            cid = qid.rsplit("_", 1)[1]
            out["c"].append({"call": f"c-{sid}-{cid}", "state": full, "questions": {qid: qv}})
            out["d"].append({"call": f"d-{sid}-{cid}", "state": small, "questions": {qid: qv}})
        meta.append(
            {
                "id": r["id"],
                "kept": kept,
                "total": total,
                "fallback": fb,
                "claims": len(cq),
                "full_chars": len(full),
                "cut_chars": len(small),
            }
        )
    for k, v in out.items():
        (HERE / f"requests_{k}.jsonl").write_text("".join(json.dumps(y) + "\n" for y in v))
    (HERE / "ledger_cut.jsonl").write_text("".join(json.dumps(m) + "\n" for m in meta))
    chars = {
        k: sum(
            len(y["state"]) + sum(len(q["instructions"]) for q in y["questions"].values())
            for y in v
        )
        for k, v in out.items()
    }
    tok = {k: round(c / 3.6) for k, c in chars.items()}
    print("tokens", tok, "total", sum(tok.values()), f"${sum(tok.values()) * 0.042e-6:.3f}")
    print("fallbacks", sum(m["fallback"] for m in meta), "of", len(meta))


if __name__ == "__main__":
    main()
