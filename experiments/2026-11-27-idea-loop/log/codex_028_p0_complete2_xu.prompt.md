# Phase 0: complete the full reads (one call)

You are one of two independent research teams building a map of prior work. Work alone.

An earlier pass by your own team (`earlier_record.md` in this folder, verbatim) marked the papers
in `papers/` as "read in part", because it reviewed only selected passages. Your job now is to
read each paper in `papers/` IN FULL and return a complete, corrected record for each.

How to read in full: page through every line of each text file with the shell (for example
`sed -n '1,120p' FILE`, then `121,240p`, and so on to the last line; `wc -l` gives the length). Use pages of AT MOST 120 lines: your tool output is truncated at
roughly 10 KB, so larger pages silently lose text. If a page comes back truncated, re-read it in
smaller pieces before moving on.
Do not skip sections, tables, references-adjacent appendices or limitations. Mark a paper
"read in full" only if you paged through every line; otherwise say exactly which line ranges or
sections you did not read and mark it "read in part". Figures that the text extraction garbled
count as not read where the prose or tables do not repeat them.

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

Return one markdown document: a table (ID, title, read status, line count you paged through)
and one section per paper with items 1 to 8. Correct anything in the earlier record that the
full read shows was wrong, and say what you corrected.
