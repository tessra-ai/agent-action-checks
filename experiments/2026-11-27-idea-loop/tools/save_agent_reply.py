"""Save a subagent's final report verbatim from its JSONL transcript.

    python save_agent_reply.py TRANSCRIPT OUT

The final report is the SubagentHandback message if there is one, else the last assistant text.
"""

import json
import sys
from pathlib import Path


def final_report(transcript: Path) -> str | None:
    last = None
    handback = None
    with transcript.open(errors="replace") as fh:
        for line in fh:
            try:
                ev = json.loads(line)
            except json.JSONDecodeError:
                continue
            msg = ev.get("message") if isinstance(ev, dict) else None
            if not (isinstance(msg, dict) and msg.get("role") == "assistant"):
                continue
            for c in msg.get("content", []):
                if not isinstance(c, dict):
                    continue
                if c.get("type") == "tool_use" and c.get("name") == "SubagentHandback":
                    handback = c.get("input", {}).get("message", "")
                elif c.get("type") == "text" and c.get("text", "").strip():
                    last = c["text"]
    return handback if handback is not None else last


def main() -> None:
    text = final_report(Path(sys.argv[1]))
    if text is None:
        sys.exit("no assistant text found")
    Path(sys.argv[2]).write_text(text)
    print(sys.argv[2], len(text))


if __name__ == "__main__":
    main()
