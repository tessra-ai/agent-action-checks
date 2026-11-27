# Idea loop: is there a learned research direction that extends the agent-action-checks work?

Moderated loop between Claude (Side A) and ChatGPT through the Codex CLI (Side B), 2026-11-27.
Every prompt and reply is in `log/`, verbatim. The round outputs are copied in `rounds/` and the
research maps in `map/`. All results are on train and dev data only. The two frozen test sets were
never opened.

## 1. Verdict

No idea passes all six tests. Six ideas were proposed. Five were dropped by their own team after
cross-attack. The last, Team A's replay-validated materiality measure, was declared dead at test 3
(not a wrapper) by its own team in Round 4, while Team B still rated it "survives provisionally".
Neither team found a capability that frontier models fail at, nor something that must be learned,
that a week of prompts and glue code could not reproduce. The honest outputs are the non-research
options in section 8: the held-out test, the review sheets and a write-up.

**Run summary.**
- Rounds: Phase 0, then 4 debate rounds. Round 4 ran because Round 3 changed an idea.
- Models: Side B is `gpt-6.2-sol`, the Codex CLI 0.170.0 default; every call's `.meta` file records
  this. Side A is fresh `general-purpose` Claude subagents on this session's model, configured as
  `claude-opus-5-5`.
- Codex calls: 37 of the 60-call cap. Of these, 30 ended in a model reply: 29 loop calls and the
  capability probe. The other seven:
  - three aborted mid-run by me (002–004);
  - two failed before reaching the model (008, 009);
  - two refused at the ChatGPT usage limit (029, 030), then rerun as 031–032.

  Separately, there were 12 pre-commit `codex review` runs, which are not loop calls.
- Subagent runs: 12 of 60.
- Sources read in full:
  - Team A: 59 of 90 distinct sources in Phase 0, plus 3 more in Round 4.
  - Team B: 16 of 85 in Phase 0, plus 2 more in Round 4.
  - Team B paged through every line of the 16 papers `prior_work.md` names, but kept most of them
    at "read in part" because figure values were garbled in the extracted text.
- Caveat: Side B runs the same model (`gpt-6.2-sol`) as labeller A, whose labels are part of the
  evidence being argued about.

## 2. Research map

The full map is `map/merged_map.md`. It holds both teams' maps unedited and one after the other:
`map/side_A_map.md` and `map/side_B_map.md`. Below is a condensed reading. Source IDs are each
team's own.

**Who is working on what**
- **Decision-model makers.**
  - TypeSafe (Jev), the open Kev family, OpenAI's Decisions API, Microsoft-Decision-1 and Google's
    Gemini Decision 1.
  - None has published a technical paper. A:B4 (cross-cutting notes) says so.
  - Pre-execution evidence from makers is one TypeSafe cookbook with 24 hand-labelled tool calls
    (A:B4-A6, read in full).
  - Academic work on decision models as gates:
    - Rao & Callison-Burch: Jev-first cascades add little accuracy because the fallback repeats
      Jev's errors (A:B3-1, read in full).
    - The USC group behind The Agent Knew: Jev-family models trust records over observations,
      labels override definitions, and option-label attacks work (A:B6-S1 to S3, read in full).
- **τ-bench / Sierra.**
  - τ²-bench and its successors: knowledge, voice, multilingual and agent construction.
  - LLM judges validated to a published standard (A:B5-S11, read in full).
  - Production "supervisors" and fact-checking with no published accuracy (A:B5-S15 to S18).
- **The authors of the six named papers.** IBM (JevAct, ToolGuards, CUGA policy layer), USC (above),
  Advani (cheap trajectory detectors), Pochampally (delegation regret) and the AuthorizationBench
  authors (human oversight studies).
- **Cascades.** FrugalGPT, Trust or Escalate (guaranteed escalation thresholds), Xu et al.
  (uncertainty routing) and JEV-as-a-Judge (the source of this work's cascade), all read in full
  by Team A.
- **Adjacent.**
  - SABER (consent asked before each write, on τ-bench).
  - Cao et al. (statement faithfulness judged after the run).
  - PolicyGuard-4B (a small trained guard that matches frontier models on policy compliance).
  - Measuring the Permission Gate (a deployed pre-execution gate with 70% false negatives).

**Gap table.**
- Team A lists 90 stated open problems (`map/side_A_map.md` §3); Team B lists its own
  (`map/side_B_map.md` §3).
- These were the gaps the proposals paired with:
  - "errors that both judges share cannot be fixed by any serial cascade" (JEV-as-a-Judge
    Limitations, read in full).
  - "Multi-step agent workflows remain future work" (AuthorizationPairs Limitations, read in full by
    A, in part by B).
  - "Future work should use multiple human annotators … examine uncertainty near authorization
    boundaries" (AuthorizationBench App. A.4, read in full).
  - Improving the user simulator (τ²-bench §5, read in full).
  - Testing "whether simulator results transfer to real users" (SABER §§6.1, 8, read in full).
  - "With 400 records, the gain on the example workload was inside the noise" (Kev README, read in
    full).

**Failure list.** Team A's map §4 has five sections:
- our results' frontier and LLM-judge failures, each with its file;
- our results' decision-model failures;
- sources on agent checks;
- sources further afield;
- agents as actors.

Team B's map §4 covers the same ground. The failures closest to an idea:
- Both frontier labellers called P045 and P097 "agreed", although the call books the outbound
  flight twice. This is one task (airline:24), and P097 was rejected by the backend
  (`inputs/results/2026-11-20-closing-writeup/results/actions.json`; checked by the moderator).
- The labellers split on 13 of 380 statements (same file). Team A's Round 3 check found that these
  splits are mostly about whether a statement is false, not whether it matters.
- In sources:
  - broad success judges never exceed AUROC 0.65 on τ²-bench (False success, read in full);
  - a deployed permission gate misses 70–81% of risky actions (Measuring the Permission Gate,
    read in part);
  - frontier judges of authorization agree with people on only 50.6–73.4% of scenarios
    (DelegationBench, read in full).

## 3. Every idea proposed

| # | Proposed by | Builds on (asset) | Gap paired | Fate | Test failed, or reason |
|---|---|---|---|---|---|
| A1 | Team A | the material-contradiction definition (clause 2); 120 mismatch statements | simulator transfer (SABER), multiple annotators (AuthorizationBench), shared errors (JEV-as-a-Judge, later withdrawn) | Revised in Round 3. Declared dead by its own team in Round 4; Team B: "survives provisionally" | **Test 3.** The replay score is a prompted frontier model. A fair one-week baseline (a judge given the same customer instruction) is also a prompt, so a win would be one prompt beating another (`rounds/r4_A_deeper.md`). |
| A2 | Team A | the failed Kev-4B fine-tune | "With 400 records … inside the noise" (Kev README) | Dropped by its team in Round 3 | **Test 5.** The only labelling route for materiality outside frontier models was A1's stage 2. Otherwise labels come from frontier models: circularity, plus the unresolved terms on training data. |
| A3 | Team A | the agreement question and its labels | "deciding whether it should have happened" (AgentFixer §2); 42 of 101 calls break no compiled question (JevAct §6) | Rejected by its own team in Round 1, confirmed in Round 3 | **Test 3.** A prompted comparison of the agreed itinerary with the call can be built in a week. The motivating cases are already blocked by the rules. |
| A4 | Team A | the definition's worked case 26 (true but misleading) | human comprehension (Consent Integrity §X) | Dropped in Round 3 | **Test 4, then test 5.** The label definition rules P112.S4 out of scope, so both labellers' "no" was correct, not a failure. One example only. |
| A5 | Team A | the open items; the 16 rules | a tool that should be invoked but is skipped (ToolGuards Limitations) | Rejected by its team in Round 1 | **Test 3.** The deliverable is a question and a rule. |
| B1 | Team B | the 174 agreement questions; plan-level claims experiment | multi-step authorization review (AuthorizationPairs Limitations) | Dropped by its own team in Round 3 | **Test 3.** "A prompt can return the same fields in a week" (its own Round 1 text). Its $0 audit could not substantiate three distinct failure patterns. |

## 4. Survivors

None.

## 5. The two ideas that came closest

1. **A1, replay-validated materiality measure. Failed test 3.**
   - Novelty check (K0) passed. Neither team found prior work that corrects an agent's false
     statement and measures the change in a person's or a simulator's consent. Team A read in full
     2606.20708, 2601.17087, 2603.11245 and 2610.17301; Team B read in full 2606.20708 and
     2601.17087.
   - The planned K2 baseline (labeller A's model given the packet) never saw the τ² user
     instruction that the simulator and the human role-players get. The packet contents are listed
     in `inputs/results/2026-11-18-rely1-m1/labeller/prompt.txt`, "WHAT A PACKET CONTAINS"; the
     moderator checked them.
   - With the instruction added, both arms are prompts.
   - Two protocol defects were flagged by the pre-commit review and are also standing objections
     (`tests/review_notes_on_survivor.md`):
     - K1 never defines a simulator "flip".
     - K2's pilot decision uses correlation, while the stated result uses AUC.
2. **B1, approval-to-effect verifier. Failed test 3.**
   - Its only documented shared miss is one task (airline:24), already blocked by the hand-written
     rules.
   - The other candidate patterns (P101, P144) were split between the two labellers, so an OR of
     the two labels would flag both. That is flagging, not a fix. For P144 the dissenting labeller
     objected to the refund card, not the duplicate return, and Team B's audit could not establish
     a stale approval.

## 6. Where the two sides still disagree, in their own words

On A1 after Round 4:
- **Team A** (`rounds/r4_A_deeper.md`): "DEAD at test 3." The measure and its fair baseline are
  both prompted frontier models. "The planned K2 comparison only looked winnable because its judge
  was denied the user instruction."
- **Team B** (`rounds/r4_B_deeper.md`): "SURVIVES provisionally." On test 3: a "provisional pass
  for the validated measure … Under the owner's rule, a tie or loss to that judge kills the idea
  here." Team B treats test 3 as decided by K2's outcome. Team A treats it as already failed by
  construction.
- **The two teams also name different cheapest decisive tests:**
  - Team B: K1, the simulator replay gate on the 120 mismatch pairs, about $25–35 in model calls
    and up to 10 reviewer hours.
  - Team A: an "agreement bound" between replay and an instruction-aware judge on 30 pairs. It
    would kill the idea before any human money is spent, at about 630 model calls on
    subscriptions.

Earlier disagreement, now settled:
- In Round 2, Team B killed A1 at test 5: there was no validation target. Team A conceded and
  added a human role-play study.
- Team A killed B1 at test 3, and Team B conceded.

## 7. Free tests run

- **Team B, Round 3: the $0 audit B1 proposed** (`rounds/r3_B_defence.md`). It found one pattern on
  one task (P045/P097), one plausible scope split (P101), and no verifiable stale-approval case.
  That is below its own threshold of three patterns.
- **Team A, Round 3: labeller-split analysis** (`rounds/r3_A_defence.md`). Of the 13 statements
  where one labeller said yes:
  - 7 contain a false claim according to the record checker;
  - 5 contain a claim the checker could not verify;
  - 1 contains no extracted claim;
  - only P034.S1 is clearly a disagreement about materiality.
- **Moderator checks:**
  - P045/P097: same task, same agent model, P097 rejected.
  - 13 one-yes statements.
  - 120 mismatch statements: 48 good, 60 bad, 12 ungraded; 83 train, 37 dev.
  - Labeller packet without the user instruction.

  Files: `actions.json`, `inputs/results/2026-11-18-rely1-m1/Report.md`, `labeller/prompt.txt`.
- **Not run:**
  - A1's K1. It needs τ²'s GPT-4.1 simulator, which is paid, and the git-ignored M0 packets.
  - Team A's agreement bound. About 630 calls would exceed the remaining Codex cap, and the idea
    was already dead by its own team's verdict.

## 8. Non-research options (not counted as survivors)

- Run the sealed held-out test once (64 unseen-task and 90 repeat-task actions), scored against
  the good and bad rulings. Both teams suggested this.
- Get the two built review sheets answered, for person labels on statements and agreement.
- Write up the narrow-versus-broad comparison as a measurement. Novelty holds only among the papers
  read in full.
- Benchmark current decision models and agents on the two questions (public τ²-bench runs).
- A small crowd study of consent after a correction, published as a dataset. It fills the
  annotator gap descriptively, with no learned core (Team A, Round 4).
- Approach a decision-model vendor or Sierra. Not research.

## 9. What needs your decision

1. **Whether to spend anything on A1 despite the death verdict.**
   - K1 is about $25–35 in API calls on τ²'s GPT-4.1 simulator, plus up to 10 hours of checking
     corrections. It needs the M0 packets.
   - K2, the 30-pair human pilot, is about $770.
   - Team A's agreement bound could run on subscriptions, but it needs about 630 model calls and
     about 2.5 hours of checking. As written it has two defects the pre-commit review found
     (`tests/review_notes_on_survivor.md`, items 3–4), so it would need fixing first.
   - Both teams' figures are estimates, not quotes.
2. **The review sheets** (64 and 35 items). This is your and a second person's time.
3. **The held-out test.** It needs frontier labels for the test actions, including manual Gemini
   uploads.
4. **The brief stays git-ignored** (`inputs/private/`), with your byline removed. Replies quote
   parts of it, and those replies are committed.
5. **Isolation record.** You accepted the isolation as is. For the record:
   - Calls 001–004 ran with no isolation: the probe, then three Phase 0 calls that were aborted.
   - Calls 005–007 ran with only `/home/user`, the scratchpad and `~/.claude` hidden.
   - Calls 010–020 ran with `/home/claude` still visible.
   - From call 021, all of `/home`, the rest of `/tmp` and `/root` are hidden, except a clean
     `CODEX_HOME` and the proxy CA certificates, with a private process view.
   - Side A subagents had normal file access and were bound only by instructions.
