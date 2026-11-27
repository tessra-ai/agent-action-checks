# Round 1: blind proposals

You are one of two independent research teams. Work alone. You will not see the other team's
proposals in this round.

## Files in this folder
- `research_map.md`: the merged research map from both teams: sources with read status, a gap
  table (stated open problems) and a failure list (where frontier models fail). Rows are labelled
  by the team that wrote them; they are not edited.
- `brief.md`: the handover brief on the work, with its "Directions on the table" section removed.
- `post.md`: the published write-up. `prior_work.md`: prior-work notes on twelve papers.
- `results/`: the result files (reports and JSON) on train and dev data. The two frozen test
  sets are not here; never try to obtain or use them.

## Your task
Propose up to 5 research ideas that EXTEND this work, starting from the failure list where
possible. For each idea:
1. Name it in one line.
2. Answer the six tests below IN ORDER. Stop at the first test it fails and say so (you may still
   list a failed idea, marked as failed at that test).
3. Give the evidence in the repo for it and against it, each citing a file under `results/` (or
   `post.md`, `prior_work.md`, `brief.md`), and any evidence in the research map, citing the
   source ID and its read status.
4. Give the cheapest test that would kill it: what to run, on what data, what result kills it,
   and what it costs (say $0 if it needs only files already here; train and dev only).

List separately, under "Non-research options", any idea that is about writing up, benchmarking
existing models or approaching a company. They do not count as research ideas.

Be blunt. "No idea clears the bar" is an acceptable answer; say so if it is yours. Do not promote
a wrapper or an orchestration layer to fill the gap. Do not steer toward the owner's own company's
product. Every claim about our data cites a file; every claim about prior work cites a source ID
and its read status. Keep quotes short. Do not name the company behind the open-source rubric judge
called "Docent".

## Our assets (as the owner listed them)
- The two narrow questions and the written definition of a material contradiction, with worked cases.
- Labels from two frontier models: 380 statements and 174 agreement questions, plus the good/bad rulings.
- The narrow-versus-broad comparison and the three-design results.
- The cascade results and Jev's trade-off curve.
- The 11 bad actions that executed with the customer agreeing on a false statement.
- The failed Kev-4B fine-tune and what it showed about data needs.
- The 16 policy rules and the model-drafted rules result.
- The open items listed in the post's "What is still open" section.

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
/home/user/agent-action-checks/experiments/2026-11-27-idea-loop/stage/r1_A

Read only the files in that folder (and the web if you need to check prior work). Return your complete proposals document as your final message; do not write files.
