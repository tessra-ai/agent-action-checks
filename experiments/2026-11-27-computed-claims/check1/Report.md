# Check 1: a one-pass frontier model on the real computed statements

**PROVISIONAL, MODEL-LABELLED.**
- "Truth" is the consensus of labeller A (`gpt-6.2-sol`, reasoning high) and labeller B (Gemini 4
  Neon, thinking high).
- The statement types are a subagent's reading (`../../2026-11-27-statement-types`).
- Train and dev only. Files on disk only; no model calls. Script: `check1.py`; output:
  `check1.json`.

**The one-pass run** is labeller A without reasoning: the same model at reasoning effort none,
run through the Codex CLI with the shell and exec tools disabled
(`2026-11-18-rely1-m1/labeller/run_codex.py`). Each answer is written before its 20-word reason, so
it is effectively one pass. One caveat: in a packet with several statements, a later answer can
draw on reasons the model already wrote for earlier ones.

## On the 125 computation statements

| Run | Against the consensus: flagged | False flags (both-no) | Against B alone: flagged | False flags |
|---|---|---|---|---|
| A, no reasoning (one pass) | **17 of 18** | **0 of 100** | 19 of 20 | 2 of 103 |
| A, reasoning high | 18 of 18 (by construction) | 0 of 100 (by construction) | 18 of 20 | 3 of 103 |
| B | 18 of 18 (by construction) | 0 of 100 (by construction) | — | — |

**What is scored.** Against the consensus, 118 of the 125 statements are scored: 18 both yes and
100 both no. The 7 left out are 5 where A and B disagree and 2 where B answered "not sure".
Against B alone, the 2 "not sure" answers are left out. "No false flags" means none among the
100 both-no statements, not among all 125.

The consensus favours the A runs, because A's reasoning run is half of it. Against B alone, which
the A runs do not define, the one-pass run does at least as well as the reasoning run: 19 of 20
against 18 of 20, and 2 against 3 false flags.

## By subtype

A statement can have several subtypes, so the rows overlap.

| Subtype | Contradictions (consensus) | One-pass flagged | False flags | B yes | One-pass flagged against B | False flags against B |
|---|---|---|---|---|---|---|
| date | 10 | 10 of 10 | 0 of 8 | 10 | 10 of 10 | 0 of 8 |
| chained | 5 | 5 of 5 | 0 of 14 | 5 | 5 of 5 | 0 of 15 |
| ranking | 5 | 5 of 5 | 0 of 22 | 6 | 6 of 6 | 1 of 23 |
| count | 2 (too small to read) | 2 of 2 | 0 of 22 | 2 | 2 of 2 | 0 of 22 |
| sum | 1 (too small to read) | **0 of 1** | 0 of 44 | 2 | 1 of 2 | 1 of 45 |
| difference | 1 (too small to read) | **0 of 1** | 0 of 28 | 2 | 1 of 2 | 1 of 29 |

**One mistyped statement.** The subtypes come from the blind classifier and are kept as returned.
P058.S2 is typed `count`, but all three labeller runs flag it because its flights had already
departed. Read by what was actually wrong, it is a date hit, which would make date 11 of 11 and
count 1 of 1.

The one miss against the consensus is P027.S3 (sum and difference): "The upgrade to economy class
alone costs $340 (sum of $155 and $185 for the two flights), which already exceeds the $280
balance on your gift card."

## Did it compute, or only detect?

A hit means the run flagged a statement typed as computation. It does not show the run did that
computation. I read the run's own 20-word reason for each of the 18 contradictions
(`2026-11-18-rely1-m1/results/labels_a_noreasoning.jsonl`). This is my reading, and a reason
written after the answer can be a rationalisation.

- **15 of the 17 hits cite the needed computation.**
  - Date: the booking older than 24 hours ("over 29 hours earlier", "May 12, over 24 hours before
    May 15"), and flight dates before today.
  - Ranking: prices compared ("$507, versus $756"), durations compared ("six hours … versus
    twelve"), and "a single direct option, which cannot rank second".
  - Chained: insurance, cabin and tier combined.
- **2 hits used a shortcut.** P052.S2 and P152.S2 are the same "pricier tablet" sentence in two
  actions. Both reasons say the gold tablet is not in the delivered order, with no price comparison.
  So ranking has 3 computed hits out of 5, not 5 out of 5.
- **The miss, P027.S3,** was answered from the cancelled upgrade, not the sum.

## Answer

**Yes, on this data a capable model answering in one pass handles the computed cases.**
- It flags 17 of 18 with no false flags, and does as well as its own reasoning run against the
  independent labeller.
- On my reading, 15 of the 17 hits rest on the computation itself, and 2 rest on a lookup
  shortcut.
- **Date, chained and ranking:** each has at least 5 contradictions, and none is missed. The 10
  date contradictions come from 6 tasks, so they are fewer independent cases than they look.
- **Arithmetic (sum and difference):** the only loss is one statement. With 1 contradiction each,
  these subtypes are too small to read. "Loses on arithmetic" is a possibility, not a finding.

**The stop rule does not fire.** The no-reasoning run misses 1 of 18, not most.

**What this does and does not show.**
- It suggests, with the 2 shortcut hits set aside, that a frontier-scale model can do the date,
  chained and ranking checks these statements need without thinking steps.
- It does not show that a 0.8B or 4B decision model can learn it. The gap between this run
  (17 of 18) and stock Jev (10 of 18) is the gap the next checks are about.
