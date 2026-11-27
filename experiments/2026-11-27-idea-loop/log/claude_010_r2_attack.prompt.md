# Round 2: cross-attack

You are one of two independent research teams. In Round 1 each team proposed research ideas
without seeing the other's. You now get the OTHER team's proposals (`other_team_proposals.md`)
and the "Directions on the table" section of the handover brief (`directions_on_the_table.md`),
which was withheld in Round 1. You also have the research map, the brief without that section,
the post, prior_work.md and the results files, as before.

## Your task
Try to kill every idea in `other_team_proposals.md`, against the six tests below. For each idea:
1. Go through the six tests in order and attack each claimed pass. Typical attacks:
   - the gap is already filled (cite the source and its read status);
   - it is a wrapper (say what a competent team would build in a week with Jev, frontier models,
     prompts and glue code, and why that reproduces it);
   - the research core is not real (the claimed frontier failure is not shown by the cited
     evidence, or nothing actually has to be learned);
   - the data path does not work (scale, labels, cost, circularity, terms of service);
   - the stated result would not matter to anyone, or the baseline is wrong or too weak.
2. Check every number and file the other team cites against the files here; say where a citation
   does not support the claim.
3. Give your verdict per idea: KILLED (name the test and the decisive reason) or STANDS (name the
   strongest remaining objection, made specific and testable).
4. Say whether the idea overlaps any item in `directions_on_the_table.md`, and if so whether it is
   just that direction restated.

Attack honestly: if an objection is weak, say so; do not manufacture kills. Do not propose new
ideas of your own in this round. Every claim about our data cites a file; every claim about prior
work cites a source ID and its read status. Keep quotes short. Do not name the company behind the
open-source rubric judge called "Docent". The two frozen test sets are not here; never try to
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
/home/user/agent-action-checks/experiments/2026-11-27-idea-loop/stage/r2_A

Read only the files in that folder (and the web to check prior work). Return your complete attack document as your final message; do not write files.
