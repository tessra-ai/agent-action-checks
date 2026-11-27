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
