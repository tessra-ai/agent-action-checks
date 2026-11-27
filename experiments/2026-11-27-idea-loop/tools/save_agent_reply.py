"""Save a subagent's final report (its hand-back message, else its last text) verbatim from its JSONL transcript: save_agent_reply.py TRANSCRIPT OUT"""
import json, sys
last = None
handback = None
for line in open(sys.argv[1], errors="replace"):
    try:
        ev = json.loads(line)
    except json.JSONDecodeError:
        continue
    msg = ev.get("message") if isinstance(ev, dict) else None
    if isinstance(msg, dict) and msg.get("role") == "assistant":
        for c in msg.get("content", []):
            if not isinstance(c, dict):
                continue
            if c.get("type") == "tool_use" and c.get("name") == "SubagentHandback":
                handback = c.get("input", {}).get("message", "")  # the hand-back is the final report
            elif c.get("type") == "text" and c.get("text", "").strip():
                last = c["text"]
last = handback if handback is not None else last
if last is None:
    sys.exit("no assistant text found")
open(sys.argv[2], "w").write(last)
print(sys.argv[2], len(last))
