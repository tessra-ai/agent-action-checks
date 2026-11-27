# Phase 0 source record

| ID | Title | Group | Read status | Shell lines paged through |
|---|---|---|---|---:|
| 2406.12045v1 | τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains | B1 · Customer-service benchmarks | Read in part. All text reviewed. Some plot data were lost in extraction. | 2,977 / 2,977 |

The supplied `papers/` directory contains one paper. The earlier record also lists `2610.17301v1`, *The Agent Knew*, but its text file is absent from the supplied directory. Its earlier entry was outside this reread and is excluded from the count.

## 2406.12045v1 · τ-bench

1. **Source.** *τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains*. Shunyu Yao, Noah Shinn, Pedram Razavi, and Karthik Narasimhan. Version 1, 17 June 2024. B1 · Customer-service benchmarks. [arXiv:2406.12045v1](https://arxiv.org/abs/2406.12045v1)

2. **Read status.** **Read in part.** Reviewed every line of the supplied extraction, including §§1–6, the references, the checklist, and Appendices A–D with their policies, code, data examples, and transcripts. Under the requested figure rule, the unread portions are the graphical values missing from the extraction and unreported elsewhere in the paper’s text: the method-specific bar heights in Figure 3, the individual curve points in Figure 4, the write-count-specific scores in Figure 6, and the per-task scores in Figure 7. Figure 5’s percentages are legible. [Supplied text](/tmp/idea-loop-iM7rTb/papers/2406.12045v1.txt)

3. **What they did.** The authors built a benchmark in which a tool-using agent follows a domain policy while conversing with a simulated customer whose exact instructions are hidden from the agent. A binary reward checks the final database state and whether the agent’s messages contain any required outputs. Their `pass^k` metric estimates the probability that all *k* independent trials succeed on the same task, averaged over tasks. (§3)

4. **Data.** Retail has 115 tasks, 500 users, 50 products, 1,000 orders, and 15 tools, seven of them writes. Airline has 50 tasks, 500 users, 300 flights across 20 US cities, 2,000 reservations, and 13 tools, six of them writes. GPT-4-0613 simulates the customer using the dialogue history without access to tool calls or results. The main comparison covers 12 models, listed below, with at least three trials per task and a 30-action cap per episode. The retail validation plot uses at least 40 GPT-4 Turbo trials per task. The manual failure audit uses one GPT-4o function-calling trajectory per retail task. (§§3–5, Tables 1–2, Appendix A)

5. **Key results.** Main `pass^1` results are percentages averaged over 115 retail tasks and 50 airline tasks. The final column weights both domains equally. All rows use native function calling except Llama 3, which uses text ReAct. (§5.1, Table 2)

   | Model | Retail | Airline | Domain average |
   |---|---:|---:|---:|
   | GPT-4o | 61.2 | 35.2 | 48.2 |
   | GPT-4 Turbo | 57.7 | 32.4 | 45.1 |
   | GPT-4-32k | 56.5 | 33.0 | 44.8 |
   | GPT-3.5 Turbo | 20.0 | 10.8 | 15.4 |
   | Claude 3 Opus | 44.2 | 34.7 | 39.5 |
   | Claude 3 Sonnet | 26.3 | 27.6 | 27.0 |
   | Claude 3 Haiku | 19.0 | 14.4 | 16.7 |
   | Gemini 1.5 Pro | 21.7 | 14.0 | 17.9 |
   | Gemini 1.5 Flash | 17.4 | 26.0 | 21.7 |
   | Mistral Large | 30.7 | 22.4 | 26.6 |
   | Mixtral 8×22B | 17.7 | 31.6 | 24.7 |
   | Llama 3 70B Instruct | 14.8 | 14.4 | 14.6 |

   GPT-4o’s retail `pass^8` was below 25%. Native function calling outperformed the text-formatted methods for the strongest models, and ReAct outperformed Act in the reported method comparison. In the separate manual retail sample, 75/115 GPT-4o episodes succeeded (65.2%). The authors attributed 4/40 failures to typos or ambiguity in simulator instructions and 36/40 to agent errors. (§§5.1–5.2, Figures 3–5)

6. **Open work, in the authors’ words.**

   - “More evaluation metrics can be added to define agent success (e.g., LM checks that certain rules are followed).” (§6, Directions for improvement)
   - “Future work can investigate alternative ways of using LMs for improving data curation and user simulation.” (§6, Directions for improvement)

7. **Failures relevant to checking actions, statements, or consent.**

   - **§3, Reward, and Appendix B.1.** A return issued without explicit confirmation can receive full reward if the final database and required message outputs match. This is an illustrative scoring gap with no reported frequency. The appendix shows that the exchange tool description requires confirmation while the implementation has no confirmation input. The airline policy also identifies flight-change and cancellation restrictions that the APIs leave to the agent.
   - **§5.1, Table 2 and Figures 3–4.** The scores in item 5 measure end-to-end task success. Even the best airline result was 35.2%, and GPT-4o succeeded on all eight trials for fewer than 25% of retail tasks under the repeated-trial metric. The authors report that adding a `think` tool did not boost function-calling performance. They give no numerical result for that intervention in the text.
   - **§5.2, Figure 5.** The 36 GPT-4o agent-caused retail failures comprised 12 wrong arguments (33.3%), eight wrong or missing pieces of information (22.2%), nine wrong decisions (25.0%), and seven partial resolutions (19.4%). These counts follow from the reported percentages and denominator. Wrong information included missing tracking IDs, incorrect totals, and prices that could change a customer’s decision. The paper gives no separate count for the decision-changing subset. Calls with nonexistent IDs averaged 0.46 per retail task for GPT-4o function calling, 2.08 for GPT-3.5 Turbo function calling, and 6.34 for GPT-3.5 Turbo Act.
   - **§5.2, Table 3.** Removing the policy changed GPT-4o `pass^1` from 61.2% to 56.8% in retail and from 33.2% to 10.8% in airline. GPT-3.5 Turbo went from 20.0% to 14.5% in retail and from 10.8% to 9.6% in airline. These are task-success rates. The paper gives no separate policy-check accuracy.
   - **§5.2, Figure 6, and Appendix A, Figure 7.** The authors report that retail tasks requiring more writes were harder for GPT-4 Turbo and GPT-3.5 Turbo, and that per-task results exposed zero-success tasks for annotation review. The extraction does not preserve the individual plot values or the number of zero-success tasks.
   - **§6 and Appendix C.2.1, one trajectory.** The simulated customer approved a keyboard exchange without being told it would use up the order’s one allowed exchange. The thermostat exchange then failed. The agent told the human handoff that the order was still `delivered`, although the preceding tool result showed `exchange requested`.
   - **§6 and Appendix C.2.2, one trajectory.** GPT-4o presented a medium-brightness lamp as matching the request for a less bright lamp, despite an available low-brightness AC model. The simulator selected and explicitly confirmed the medium-brightness lamp. The agent disclosed the one-exchange limit and listed both the old and new lamps as medium brightness before confirmation. The paper gives no aggregate rate for this kind of simulator approval error.
   - **§5.2 and Appendix C.2.3, one trajectory.** GPT-4o retrieved both orders but left the non-jigsaw order’s incorrect address unresolved. It completed three of the four annotated writes: the profile address update, the jigsaw order address update, and the jigsaw item change.

8. **Relevance.** τ-bench models customer-service tasks as partially observable decision processes and illustrates why an action gate must check the scope and factual basis of consent before a write, even when the final state matches the expected outcome.

**Corrections to the earlier record.** The supplied directory contains one paper, rather than the two listed in the earlier record. The unread scope for τ-bench is now limited to the missing plot data specified in item 2. The full transcripts clarify that the lamp failure involved a suitability claim and explicit confirmation after disclosure of the one-exchange limit. They also show the incorrect status claim in the thermostat handoff and resolve an inconsistency in §5.2’s jigsaw summary: the agent retrieved both orders, but corrected only one order address, along with the profile address.

**Count for the supplied `papers/` directory** · 1 source found · 0 read in full · 1 read in part · 0 not obtained.