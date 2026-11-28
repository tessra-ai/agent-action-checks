# Shared instructions for the research-map subagents

**Goal.** Map recent work on predicting the result of an agent's action *before* it is executed:
- language world models for software, web or computer agents;
- tool-outcome, observation or API-response prediction;
- dry-run and replay substitutes;
- learned simulators built from interaction logs.

We care most about *business tool calls*: refunds, bookings, cancellations, payments and account
changes, of the kind τ²-bench airline and retail have. That means whether the system accepts or
refuses a call, why, and its effects (amounts, payment method, records changed).

**Reading rule.**
- Read each source IN FULL from its full text: the arXiv PDF converted with `pdftotext -layout`, or
  the full HTML. An abstract alone never counts.
- Save each PDF and its text under
  /home/user/agent-action-checks/experiments/2026-11-28-outcome-predictors/part1/papers/<arxiv-id>/
- Status for each source is one of:
  - **read in full**: every section; the appendices skimmed is fine, but say so;
  - **read in part**: say which parts;
  - **not obtained**: say why.
- Do not report a number you did not see in the text. Quote the authors where you state what they
  say is unsolved, with the section.

**For each source, record:**
1. Bibliographic details: title, authors, arXiv id and version, date. Status.
2. What is predicted: next observation, page, state diff, success or failure, the return value?
3. Which environment: web, code, OS/GUI, games, tool APIs, customer service or business tools?
4. How the predictor is built and trained: prompted LLM, fine-tuned (which base, how much data,
   from what logs), or a learned simulator.
5. How accuracy is measured, and the reported numbers with denominators.
6. What the authors say is unsolved or hard (quoted, with section).
7. Is it offered as a product, service or standard API? Who builds it?
8. Does it treat real systems with no simulator, and what does it say about that case?
9. Citations worth following one step: give the id and why.

**Then follow those citations one step.** Read the most relevant 3–6 in full, with the same record
for each.

**Output.** Write ONE markdown report to the path given in your task. It has a table of sources
(id, title, status, environment, what is predicted) and then the per-source records. End with
short answers, from your sources only, to these questions:
- (a) Has anyone packaged outcome prediction as a product or standard API? Who is closest?
- (b) Does anyone predict outcomes for business tool calls (refunds, bookings, cancellations) as
  opposed to web pages, code or games?
- (c) What do the papers say is the hard part?
- (d) What do they say about real systems with no simulator, including where training data would
  come from?

Mark anything uncertain as uncertain. Your final message should give the report's path and a
five-line summary.
