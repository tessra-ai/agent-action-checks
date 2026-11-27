# Check 2: what the literature already shows

**Method.** Fresh subagents read each paper in full from the arXiv PDF. Their reports are verbatim
in `log/` (`read_<id>.reply.md`), with the prompt next to each. The PDFs and texts sit in `papers/`,
which git ignores. No figures here come from abstracts, with one exception that is flagged.

## What was read

| Paper | Version | Read | Computation types tested | Models | One-pass model fine-tuned on them? |
|---|---|---|---|---|---|
| What Can't Jev Decide? (2610.24929) | v1 | in full | lookup; chained state over k updates; verifying a stated summary against a log; JevBench-hard (policies, dates, multi-step rules, not split by type) | Jev; Kev 0.8B/4B/9B/27B; 17 other open decision models; Qwen3.8-27B thinking | **No.** It re-trains the Kev recipe on a different backbone and trains a hand-off (abstain) option (§5.3). Neither trains the computation. The authors leave open "whether training on such decisions … can move the limit" (§7). |
| ThinkJev (2610.37732) | v1 | in full | dates (comparison, deadlines), counting, chained rules, multi-step arithmetic, negation, logic grids, graphs, scheduling; all with code-computed labels | Qwen3.5 4B/9B/27B, Qwen3.8-27B (one pass versus thinking) | **No.** "ThinkJev trains nothing." |
| Typed decision models: evidence audit (2609.32160) | v1 | in full | a review of 28 papers, no experiments; reports one-pass weakness on multi-step arithmetic and derivation | mostly Jev | The audit reports **no** fine-tuning on dates, rankings or arithmetic. Its corpus includes this-that-model-1.0, which trained on grid-world tasks with counting and search (next row). |
| this-that-model-1.0 (2609.23886), cited by the audit for arithmetic | v1 | in full | spatial grid-world questions (local geometry, counting, shortest-path search); multi-step arithmetic **only in the abstract** | 1.88B one-pass model, fully fine-tuned; Jev; frontier models | **Yes, on spatial tasks.** 60,200 simulator-labelled questions. |
| Let Me Speak Freely? (2408.02442), cited by the audit | v3 | in full | GSM8K arithmetic, last-letter, state tracking; under format restrictions | prompted generative LLMs | **No.** No training at all. |
| CRANE (2502.09061), cited by the audit | v4 | in full | GSM-Symbolic arithmetic and FOLIO logic, as generation | prompted generative LLMs | **No.** "we do not consider task-specific fine-tuning" (§1). |

JEV-as-a-Judge (2609.26550), the audit's other arithmetic citation, was already read in full in
the closing write-up (`../../2026-11-20-closing-writeup/prior_work.md`). It also trains nothing.

## What they found on our types (untrained one-pass models)

**ThinkJev (code-labelled families).**

| Family | Qwen3.5-27B one pass | Thinking | Items |
|---|---|---|---|
| Date comparison | 35.5% | 99.0% | n=293 |
| Multi-step arithmetic | 37.5% | 100.0% | n=288 |

- One-pass accuracy falls with the number of steps: 66.6% at level 1, 39.3% at level 4.
- Qwen3.5-4B in one pass scores about 41% on the generated computation families.

**What Can't Jev Decide?**
- **Lookup.** Jev gets 105 of 105 cells right.
- **Chained state at k=16 updates.**

  | Model | Correct |
  |---|---|
  | Jev | 64% |
  | Kev-27B | 88% |
  | Kev-4B | 41% |
  | Kev-0.8B | 18% |

- **Cause.** Jev's errors come from interference by similar records, not from length: with the
  other users' entries removed, Jev scores 100%. Kev-4B stays at 67% even then.
- **Verifying a stated summary against a log** (2610.24929 Table 6). The balanced accuracy is my
  average of the two rates, not the paper's figure.

  | Model | Rejects stale summaries | Accepts correct ones | Balanced accuracy |
  |---|---|---|---|
  | Jev | 70% | 92% | about 81% |
  | Kev-4B | 38% | 88% | about 63% |
  | Kev-0.8B | 41% | 66% | about 54% |

  Kev-4B and Kev-0.8B are weak mainly at catching the wrong claim. Missing a contradiction is the
  error that matters for our checks.

**this-that-model-1.0.** The audit cites it for multi-step arithmetic, but the claim (0.560 against
0.98–1.00 for frontier models) appears **only in the abstract**, with no denominator, data or
method in the body. It is a claim, not a measurement.

**No paper tested agent statements against tool records.** The nearest is "is this summary
correct?" against a synthetic log (2610.24929 §3.5).

## The one fine-tuning result: this-that-model-1.0

A 1.88B one-pass model was trained on 60,200 fresh simulator-labelled questions.

**Gains on the full benchmark.** These items are new and do not overlap the training data. The
benchmark mixes trained and held-out question families.

| | Before | After |
|---|---|---|
| Full benchmark | 0.409 | 0.839 |
| JSON-rendered states | 0.373 | 0.936 |

On the 2,250-question subset, after training: 0.873 on the trained families and 0.834 on the
held-out ones. The paper gives no before-training split by seen and unseen family.

**Out of distribution, new question shapes: mixed.**

| Held-out family | Result | Chance |
|---|---|---|
| Relative geometry | 0.980 (transferred) | |
| Distance parity | 0.515 | 0.500 |
| Plan progress | 0.276 | 0.333 |
| Local counting | 0.570 | |

**Search-type families even after training.** First move 0.508, reachable 0.546, distance band
0.668.

The authors' words: "no amount of data of that shape moved it" (§5).

These are spatial grid tasks, not dates, rankings, sums or eligibility. It is the only direct
evidence on fine-tuning a one-pass model on computed decisions, and it is about a different family
of computations.

## Proposed fixes

- **Thinking tokens.** ThinkJev; CRANE (reasoning before a constrained answer).
- **Escalation.**
  - On low confidence: the audit; What Can't Jev Decide?
  - A trained hand-off option: What Can't Jev Decide? §5.3. Kev-4B's handed-off errors rose from
    23% to 47%, but errors inherited from a stale summary were still caught only 3–9% of the
    time.
- **Narrower inputs.** Give the model only the records the decision needs (What Can't Jev Decide?
  §3.4; this-that-model).
- **Decomposition into atomic questions,** which the audit lists as unmeasured.
- **Training on such decisions** is proposed as open by 2610.24929 and is untested everywhere.

## What these papers predict for our experiment

1. **Stock Kev-0.8B and Kev-4B should be weak on the computed statements,** near chance for 0.8B,
   especially where the packet holds many similar records (other reservations, other orders). That
   is the interference effect.
2. **Fine-tuning on about 2,000 scripted statements should give clear gains on held-out entities
   with the same templates.** This is by analogy to this-that-model's trained families (0.873 after
   training). That paper reports no before-and-after for those families alone.
3. **Transfer to new phrasings and to real agent statements is the open question.**
   - The only fine-tuning evidence shows transfer to some new question shapes and not to others.
   - Its training set was 30 times larger than ours.
   - Multi-step and chained checks are where it should break first (ThinkJev's difficulty levels;
     CRANE's theory). Single comparisons, such as "within 24 hours" or "the pricier of two", are
     the easier case.
4. **Expect overconfident errors.** Confidence is unlikely to flag errors where the agent's claim
   anchors the model (the stale-summary result).

## Has anyone already done it? Does a stop rule fire?

**No paper has run this experiment.** Among the papers read, nobody fine-tuned a one-pass model to
verify customer-service statements against records: dates, rankings, sums, counts or chained
eligibility over orders and reservations. Nobody tested such a model on held-out entities or on
agent statements against tool records.

The closest prior result is this-that-model-1.0. It fine-tuned a one-pass model on spatial search
and geometry questions over grid maps. It then tested transfer to families it never trained on.
One of those, local counting ("reach two"), appeared in no training question and scored 0.570.
That is computed decisions, but not our domain or our verification task.

**The second stop condition is ambiguous, not met.** The one fine-tuning result shows some
out-of-distribution failure, but on spatial search tasks, not our types, and with partial transfer
elsewhere. It does not show that fine-tuned one-pass models fail to learn our types out of
distribution. I read it as a warning, not a stop.

**A caveat on scale.** Our real statements are mostly single comparisons (a 24-hour window, the
cheapest of a few options), the kind ThinkJev's level-1 items represent. That level is where
untrained one-pass models do best (66.6%), so it is also where training has the best chance.
