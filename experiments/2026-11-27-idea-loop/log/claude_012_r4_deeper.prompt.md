# Round 4: go deeper on the one surviving idea

You are one of two independent research teams. After three rounds, exactly one idea survives,
provisionally: Team A's revised "replay flip score for materiality, validated against human
role-play choices". Its owner's Round 3 document is `surviving_idea.md` (read its "Idea 1" section
and kill tests K0–K2); the attack it answered is `round2_attack.md`. Team B dropped its own idea in
Round 3. You also have the research map, the full handover brief, the post, prior_work.md and the
results files.

## Your task
1. **Re-read the closest papers IN FULL.** Pick the two or three papers closest to this idea and
   read each in full (every section and appendix; say if you could not). You must include arXiv
   2606.20708 ("Simulated Customers Never Walk Away"): this is the owner's kill test K0. Candidates
   named so far: 2606.20708, 2601.17087 ("Lost in Simulation"), 2603.11245, and The Agent Knew
   (2610.17301, CAPE-Bench). For each, record what it does, on what data, what it reports, and
   whether it already measures a change in a person's or a simulator's decision when an agent's
   false statement is corrected.
2. **State exactly what would be new** against each of those papers, in one or two sentences each.
   If one of them already does it, say so: the idea is then dead at test 2/3.
3. **Re-run the six tests** on the revised idea, in order, with your own verdict for each.
4. **Name the single cheapest decisive test**: what to run, on what data (train and dev only), what
   result kills the idea, what result keeps it alive, and its cost. Say whether it can run on the
   owner's subscriptions alone (Claude, ChatGPT/Codex, no API keys, no paid calls) or needs money,
   new labels or compute.
5. **Final verdict**: SURVIVES (passes all six tests, pending its decisive test) or DEAD (the test it
   fails and why).

Every claim about our data cites a file; every claim about prior work cites a source and its read
status. Keep quotes short. Do not name the company behind the open-source rubric judge called
"Docent". The two frozen test sets are not here; never try to obtain or use them.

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
/home/user/agent-action-checks/experiments/2026-11-27-idea-loop/stage/r4_A

Read only the files in that folder and the web. For downloads, put each paper in its own new folder under /home/user/agent-action-checks/experiments/2026-11-27-idea-loop/papers/side_a/r4/. Return your complete document as your final message.
