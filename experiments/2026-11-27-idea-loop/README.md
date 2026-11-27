# Idea loop (2026-11-27)

A moderated research-and-vetting loop between Claude (side A: fresh subagents) and ChatGPT
(side B: fresh Codex CLI calls, default model, read-only sandbox, run from a temp folder holding
only that round's files). The final report is `Report.md`.

- `log/`: every prompt and reply, verbatim. `codex_NNN_*.prompt.md` / `.reply.md` / `.meta` and
  `claude_NNN_*.prompt.md` / `.reply.md`. Raw Codex transcripts (`*.stderr.txt`, `*.stdout.txt`)
  stay local and are git-ignored, because they echo third-party paper text.
- `prompts/`: the prompt sources. `tools/`: the call wrappers.
- `inputs/`: what both sides were given: the post, prior_work.md and a results bundle copied from
  this branch (reports and train/dev results; split files and per-action files that list test
  actions are left out). `inputs/private/` holds the handover brief and is git-ignored.
- `stage/` (git-ignored): the moderator builds one folder per call from `inputs/` and the paper
  texts before running `tools/run_codex_*.sh`; the runners stop if a folder is missing.
- `papers/` (git-ignored): extracted paper texts.
- `map/`, `rounds/`, `tests/`: phase outputs.

**Reading Codex links.** Codex replies cite files by the absolute path of their per-call temp
folder (for example `/tmp/idea-loop-4bviJ3/results/...`). Those folders are deleted after each call.
They held copies of the staged inputs: `results/...` is `inputs/results/...`, `post.md` and
`prior_work.md` are `inputs/`, `research_map.md` is `map/merged_map.md`, and `brief.md` is the
git-ignored private brief. Replies are kept verbatim, so the paths are not rewritten.
