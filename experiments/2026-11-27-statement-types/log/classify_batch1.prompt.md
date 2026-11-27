# Classify statements by what verifying them needs

Each file in your folder is one packet about a customer-service agent's proposed action: the
conversation, the proposed call, the company policy, an evidence ledger (every record the agent
looked up, with its full result) and, at the end under "# Questions", a list of agent statements
with IDs like `[P002.S4]`.

For EVERY statement listed under "# Questions" in every file, decide what it would take to check
the statement against the records in that packet's evidence ledger (and the proposed call). Do
not judge whether the statement is true or false. Only classify what checking it requires.

Types (pick one):
- `computation`: checking it needs at least one of these operations on record values. Name the
  subtype(s):
  - `sum` (adding amounts, e.g. a total, a balance after several items),
  - `difference` (subtracting, e.g. a price difference, a refund amount, remaining balance),
  - `ranking` (comparing or ranking across several items or options, e.g. "cheapest", "only",
    "the earliest", "none of"),
  - `count` (counting items, passengers, bags, segments),
  - `date` (a date or time calculation, e.g. within 24 hours, days since booking, before a date),
  - `chained` (a condition that chains across several records, e.g. membership tier changes a
    fee that depends on cabin and bag count).
- `lookup`: the value can be read directly from a single record field, with no operation (e.g. an
  order's status, an item's price, a flight's departure time, a payment method on file).
- `not_checkable`: the records cannot settle it (an offer, a question, a promise about the
  future, an opinion, a restatement of what the customer said, a policy paraphrase, a greeting,
  a heading).

Rules:
- If a statement makes several claims, classify by the hardest one needed to check it
  (computation beats lookup beats not_checkable).
- Use only the packet. Do not look for or use any other file.
- Return ONLY JSON lines, one per statement, in this exact form, with no other text:
  {"id": "P002.S4", "type": "computation", "subtypes": ["sum"], "what": "<12 words max: the
  records and the operation needed, or why it is lookup / not checkable>"}
- Cover every statement ID in every file. At the end, add one line:
  {"count": <number of statements you classified>}

## Your folder
/home/user/agent-action-checks/experiments/2026-11-27-statement-types/stage/batch1

Read only the files in that folder. Return the JSON lines as your final message.
