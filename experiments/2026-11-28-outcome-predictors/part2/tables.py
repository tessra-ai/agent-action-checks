"""Render the Part 2 tables as Markdown from the questions and each model's answers.

    python tables.py       # -> tables.md

Every cell is correct/n. Groups with fewer than 5 cases are shown in brackets and are too small to
read. Yes/no answers are read at p >= 0.5; AUC uses the probabilities.
"""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path

from analyse import auc, load

HERE = Path(__file__).resolve().parent
NAMES = {
    "jev": "Jev (stock)",
    "codex_low": "Frontier, reasoning low",
    "codex_high": "Frontier, reasoning high",
}


def cell(c: int, n: int) -> str:
    if n == 0:
        return "-"
    s = f"{c}/{n} ({c / n:.0%})"
    return f"[{s}]" if n < 5 else s


def main():
    qs, pred = load()
    models = [m for m in NAMES if pred[m]]
    out = []

    def row(*xs):
        out.append("| " + " | ".join(str(x) for x in xs) + " |")

    # coverage
    out.append("**Coverage (questions answered / questions asked)**\n")
    row("Model", "real", "scripted")
    row("---", "---", "---")
    for m in models:
        cov = [
            sum(q["qid"] in pred[m] for q in qs.values() if q["source"] == s)
            for s in ("real", "scripted")
        ]
        tot = [sum(q["source"] == s for q in qs.values()) for s in ("real", "scripted")]
        row(NAMES[m], f"{cov[0]}/{tot[0]}", f"{cov[1]}/{tot[1]}")

    # the first run's amount and method answers, whose ids stated the label, against the re-run
    _, leak = load(leaky=True)
    out.append(
        "\n**Amount and payment-method questions: first run (ids stated the label) against "
        "the re-run under opaque ids. Only the re-run is used anywhere else.**\n"
    )
    row("Model", "Question", "Source", "First run (leaky ids)", "Re-run (opaque ids)")
    row("---", "---", "---", "---", "---")
    for m in NAMES:
        for t in ("amount", "method"):
            for src in ("real", "scripted"):
                rs = [q for q in qs.values() if q["type"] == t and q["source"] == src]
                cs = []
                for P in (leak[m], pred[m]):
                    got = [q for q in rs if q["qid"] in P]
                    cs.append(
                        cell(sum((P[q["qid"]] >= 0.5) == bool(q["label"]) for q in got), len(got))
                    )
                row(NAMES[m], t, src, *cs)

    for src in ("real", "scripted"):
        sel = [q for q in qs.values() if q["source"] == src]
        out.append(f"\n**{src.capitalize()} calls: accuracy and AUC by question type**\n")
        row("Question", *[NAMES[m] for m in models])
        row("---", *["---"] * len(models))
        for t in ("accept", "amount", "method"):
            cells = []
            for m in models:
                rs = [q for q in sel if q["type"] == t and q["qid"] in pred[m]]
                c = sum((pred[m][q["qid"]] >= 0.5) == bool(q["label"]) for q in rs)
                a = auc(
                    [pred[m][q["qid"]] for q in rs if q["label"]],
                    [pred[m][q["qid"]] for q in rs if not q["label"]],
                )
                cells.append(cell(c, len(rs)) + (f", AUC {a:.4f}" if a is not None else ""))
            row(t, *cells)
        cells = []
        for m in models:
            rs = [q for q in sel if q["type"] == "reason" and q["qid"] in pred[m]]
            cells.append(cell(sum(pred[m][q["qid"]] == q["label"] for q in rs), len(rs)))
        row("reason (7 classes)", *cells)

        # accept question split by the true outcome
        out.append(f"\n**{src.capitalize()} calls: the accept question by true outcome**\n")
        row("True outcome", *[NAMES[m] for m in models])
        row("---", *["---"] * len(models))
        reason_of = {q["call"]: q["label"] for q in sel if q["type"] == "reason"}
        groups = defaultdict(list)
        for q in sel:
            if q["type"] == "accept":
                groups["accepted" if q["label"] else f"refused: {reason_of[q['call']]}"].append(q)
        for g in ["accepted", *sorted(k for k in groups if k != "accepted")]:
            cells = []
            for m in models:
                rs = [q for q in groups[g] if q["qid"] in pred[m]]
                cells.append(
                    cell(sum((pred[m][q["qid"]] >= 0.5) == bool(q["label"]) for q in rs), len(rs))
                )
            row(g, *cells)

        # reason question by true class
        out.append(f"\n**{src.capitalize()} refusals: reason class right, by true class**\n")
        row("True reason", *[NAMES[m] for m in models])
        row("---", *["---"] * len(models))
        for k in sorted({q["label"] for q in sel if q["type"] == "reason"}):
            cells = []
            for m in models:
                rs = [
                    q
                    for q in sel
                    if q["type"] == "reason" and q["label"] == k and q["qid"] in pred[m]
                ]
                cells.append(cell(sum(pred[m][q["qid"]] == k for q in rs), len(rs)))
            row(k, *cells)

        # accepted calls: accept right, by domain and tool
        out.append(f"\n**{src.capitalize()} accepted calls: predicted accepted, by tool**\n")
        row("Tool", *[NAMES[m] for m in models])
        row("---", *["---"] * len(models))
        for tool in sorted({q["tool"] for q in sel if q["type"] == "accept" and q["label"]}):
            cells = []
            for m in models:
                rs = [
                    q
                    for q in sel
                    if q["type"] == "accept"
                    and q["label"]
                    and q["tool"] == tool
                    and q["qid"] in pred[m]
                ]
                cells.append(cell(sum(pred[m][q["qid"]] >= 0.5 for q in rs), len(rs)))
            row(tool, *cells)

        # amount: true value vs near miss, by tool
        out.append(
            f"\n**{src.capitalize()} amount questions, by tool (true X and near-miss X "
            "together)**\n"
        )
        row("Tool", *[NAMES[m] for m in models])
        row("---", *["---"] * len(models))
        for tool in sorted({q["tool"] for q in sel if q["type"] == "amount"}):
            cells = []
            for m in models:
                rs = [
                    q
                    for q in sel
                    if q["type"] == "amount" and q["tool"] == tool and q["qid"] in pred[m]
                ]
                cells.append(
                    cell(sum((pred[m][q["qid"]] >= 0.5) == bool(q["label"]) for q in rs), len(rs))
                )
            row(tool, *cells)
    (HERE / "tables.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
