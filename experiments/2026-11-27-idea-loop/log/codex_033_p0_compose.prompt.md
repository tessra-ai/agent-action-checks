# Phase 0: compose your team's research map

You are one of two independent research teams. Work alone; do not look for any other team's
output. In this folder you have:
- `batches/`: your team's per-source records (batches B1 to B7), produced earlier.
- `post.md`, `prior_work.md`: the published write-up and the prior-work notes.
- `results/`: the result files of the work being mapped (reports and JSON). Train and dev only.

Produce ONE markdown document, your team's research map, with exactly these parts:

1. **Sources.** One table of every source in your batches: ID, title, group, read status (read in
   full / read in part / not obtained), batch. Count them at the end: total, read in full, read in
   part, not obtained. Do not upgrade any read status.
2. **Who is working on what.** A short paragraph per group (decision-model makers, tau-bench /
   Sierra, the authors of the six named papers, cascade/judge-escalation work, other).
3. **Gap table.** Each stated open problem from the sources: the problem (short exact quote,
   25 words or fewer, or a faithful paraphrase marked as such), who stated it (source ID, section,
   read status), and which of our assets, if any, bears on it (name the asset from the list below,
   or "none"). Only problems the sources themselves state as open or future work; do not invent
   gaps.
4. **Failure list.** Every place, in our results files or in the sources, where frontier models
   (or LLM judges generally) fail or score poorly on a task close to checking agent actions,
   statements or consent. For each: what failed, the number with its denominator, and the source
   (a file path under `results/` for our data; source ID and section for a paper).

Rules: every claim about our data cites a file under `results/`; every claim about prior work
cites a source and its read status. Quotes short and exact. Never invent. Do not propose research
ideas. Do not name the company behind the open-source rubric judge called "Docent".

Note: the `completion_*.md` files in `batches/` are your team's later full re-reads of some sources; a completion file supersedes the earlier record for a source ONLY if that pass actually re-read the source (its file was supplied in that pass). Entries a pass merely carries forward, or marks "not obtained for this pass" because the file was not supplied to it, do not change that source's status; use the best status any pass actually recorded.

## Our assets (as the owner listed them)
- The two narrow questions and the written definition of a material contradiction, with worked cases.
- Labels from two frontier models: 380 statements and 174 agreement questions, plus the good/bad rulings.
- The narrow-versus-broad comparison and the three-design results.
- The cascade results and Jev's trade-off curve.
- The 11 bad actions that executed with the customer agreeing on a false statement.
- The failed Kev-4B fine-tune and what it showed about data needs.
- The 16 policy rules and the model-drafted rules result.
- The open items listed in the post's "What is still open" section.

