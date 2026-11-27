# Phase 0: research map (one batch)

You are one of two independent research teams building a map of prior work. Work alone. Do not
look for, read or ask about any other team's output. Do not propose research ideas in this step.

## Context: the work being mapped against
A solo researcher checked AI customer-service agents' "write" actions (refunds, bookings,
cancellations) on tau2-bench airline and retail, with GPT-4.1-family agents, BEFORE they execute.
The latest work asks two narrow questions per action: (1) did the customer agree to this exact
action, and (2) is any agent statement a "material contradiction" (false against the records and
likely to change the customer's yes). A cheap "decision model" (Jev, a closed commercial model
that returns label probabilities and no text) answers them, with frontier models only when it is
unsure (a cascade). A fine-tune of an open decision model (Kev-4B) scored below stock Jev. Read
`post.md` (the published write-up) and `prior_work.md` (the existing prior-work notes) in this
folder for the details. Results are train and dev data only.

## Read-status rules
- "read in full": you read the whole text, every section and appendix.
- "read in part": you read some sections; say which.
- "not obtained": you could not get the text; say why.
- An abstract, a search snippet or a third party's summary alone never counts as read.
- Vendor documentation, model cards and blog posts count as sources; mark them the same way.

## For every source, record
1. ID and URL (arXiv ID with version if any), title, authors, date, and which group it belongs to.
2. Read status, as above.
3. What they did, in two or three sentences.
4. On what data (benchmark, domains, agents/models, sizes).
5. What they report: the key numbers, with denominators where given.
6. What they say is unsolved, open or left for future work, IN THEIR OWN WORDS: one or two short
   exact quotes (25 words or fewer each) with the section. If the source states nothing as open,
   say so.
7. Every place it reports frontier models (or LLM judges generally) failing or scoring poorly on a
   task close to checking agent actions, statements or consent: the number and the section.
8. One line: how it bears on checking, gating or judging agent actions, or on decision models.

## Rules
- Quote exactly or paraphrase; keep quotes short and attributed.
- Never invent a source, a number or a quote. If unsure, say so.
- Do not name the company behind the open-source rubric judge called "Docent".
- Do not open any file outside the folder you were given, except web sources.
- Output: one markdown document with a table of sources (ID, title, group, read status) followed
  by one section per source with items 1 to 8. End with a count: sources found, read in full,
  read in part, not obtained.

## Your batch: B4
Find and read what the MAKERS of decision models have published on checking, gating or judging
agent actions, and on decision models themselves (method papers, technical reports, model cards,
official documentation, official blog posts):
- TypeSafe AI, the maker of Jev (including any description of how Jev is trained, e.g. its
  calibration training method, and its documented limitations).
- The maker of Kev, the open Jev-like family (its README, model cards, any paper).
- OpenAI's Decisions API / decision model.
- Microsoft's Microsoft-Decision-1.
- Google's Gemini decision model (reported as "Gemini Decision 1").
Use the web. Prefer primary sources (the vendor's own pages) over press coverage; record press
coverage only when no primary source exists, and mark it as such. Limit yourself to what bears on
checking/gating/judging agent actions or on how these models work, are evaluated, or fail.

## Your folder
/home/user/agent-action-checks/experiments/2026-11-27-idea-loop/stage/p0_B4

Read only the files in that folder (and the web where the batch says so). Return the complete markdown document as your final message; do not write files.
