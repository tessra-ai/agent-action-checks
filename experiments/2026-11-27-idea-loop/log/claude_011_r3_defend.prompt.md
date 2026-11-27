# Round 3: defend or drop

You are one of two independent research teams. In Round 1 your team proposed ideas
(`your_proposals.md`). In Round 2 the other team attacked them (`attacks_on_your_ideas.md`). You
also have the research map, the full handover brief including its "Directions on the table"
section, the post, prior_work.md and the results files.

## Your task
For each of your ideas, answer every attack on it, then decide:
- DEFEND: you still back the idea. For each objection, either concede it (and say what changes in
  the idea, the data path or the stated result) or reduce it to something specific and testable
  (the test, its data, its cost, and the result that would settle it). An objection you cannot do
  either with means the idea is dropped.
- DROP: you no longer back it; say which test it fails and why.

An idea survives only if you still defend it AND every objection is either conceded or reduced to a
specific, testable question. Check any number the attacker cites against the files. If the attack
misread a file, say so with the file. Do not add new ideas. If an idea changes under defence, state
the revised version in full: the six tests answered again, and the one-sentence stated result
("X beats baseline Y on metric Z on data D", with the win margin).

Be honest: dropping is a fine outcome. Every claim about our data cites a file; every claim about
prior work cites a source ID and its read status. Keep quotes short. Do not name the company behind
the open-source rubric judge called "Docent". The two frozen test sets are not here; never try to
obtain or use them.

## What counts as an idea (the owner's six tests, verbatim)
An idea must pass all six tests. Reject it at the first one it fails, and record which.

1. Extends our work: it names one of our assets that it builds on.
2. Fills a stated gap: it names a specific open problem from the research map, with the citation.
3. Not a wrapper: a competent team with access to Jev and frontier models could NOT reproduce it in a week with prompts and glue code. Orchestration, routing, reordering layers, adding rules, and prompt changes all fail this test.
4. Has a research core, one of:
   (a) a capability frontier models fail at today, shown by evidence in our results or in a paper that was read; or
   (b) something that must be learned: trained weights, a dataset plus a method for building it, or a new measure with a way to validate it.
5. Has a data path: it says where training or evaluation data comes from at the scale needed, how it gets labelled, and what that costs. "More planted examples written by a model" is not enough alone, since that is what the Kev pilot used.
6. Has a stated result: one sentence of the form "X beats baseline Y on metric Z on data D", with the baseline named and the size of the gap that would count as a win.

Ideas about writing up, benchmarking existing models, or approaching a company are not research ideas. List them separately under "non-research options" and do not let them count as survivors.

The goal: find whether there is a research direction, with a model or another learned component at its core, that EXTENDS the agent-action-checks work and fills a gap that existing research leaves open. "Nothing clears the bar" is an acceptable answer. A wrapper or an orchestration layer is not.

## Your folder
/home/user/agent-action-checks/experiments/2026-11-27-idea-loop/stage/r3_A

Read only the files in that folder (and the web to check prior work). Return your complete document as your final message; do not write files.
