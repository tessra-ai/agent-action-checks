"""Score the questions with OpenAI's default Codex model on the ChatGPT sign-in, in batches.

    python run_codex.py --effort low    # lowest reasoning the model accepts; "none" is refused
    python run_codex.py --effort high     # reasoning on
    python run_codex.py --effort low --set opaque   # opaque/questions.jsonl
                                                    #   -> runs/opaque_codex_low

Isolation as in experiments/2026-11-18-rely1-m1/labeller/run_codex.py: its own Codex home holding
only a copy of the sign-in file; --ephemeral, --ignore-user-config, --ignore-rules; memories,
apps, plugins, skills, the shell and exec tools off; a private mount namespace in which /home/user
(every repo), /root (other than the CA bundle and that Codex home) and /tmp are empty;
--sandbox read-only. The model sees only the prompt: the records, the tool description, the call
and the question, never the tool's source or the call's result.

Batches hold 15 questions of one type; two questions about the same call never share a batch.
Resumable; a reply that fails to parse or misses an id is rerun fresh (3 attempts). Every attempt
is logged (model, effort, CLI version, tokens; never a credential).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import REASONS

HERE = Path(__file__).resolve().parent
CODEX_HOME = Path("/root/.codex-outcome")
BATCH = 15
KEEP_ENV = (
    "PATH",
    "LANG",
    "LC_ALL",
    "TERM",
    "HTTPS_PROXY",
    "HTTP_PROXY",
    "NO_PROXY",
    "https_proxy",
    "http_proxy",
    "no_proxy",
    "SSL_CERT_FILE",
    "NODE_EXTRA_CA_CERTS",
    "REQUESTS_CA_BUNDLE",
    "CURL_CA_BUNDLE",
)
LIMIT = re.compile(
    r"usage limit|rate limit|quota|too many requests|\b429\b|try again (at|in)", re.I
)
MODEL = re.compile(r"^model:\s*(\S+)", re.M)
EFFORT = re.compile(r"^reasoning effort:\s*(\S+)", re.M)
TOKENS = re.compile(r"tokens used\s*\n?\s*([\d,]+)", re.I)
ISOLATE = r"""
set -e
mkdir -p /run/keep/ccr /run/keep/home /run/keep/pack /run/keep/out
mount --bind /root/.ccr /run/keep/ccr
mount --bind "$CODEX_HOME_SRC" /run/keep/home
mount --bind -o ro "$PACK_SRC" /run/keep/pack
mount --bind "$OUT_SRC" /run/keep/out
mount -t tmpfs none /root
mkdir -p /root/.ccr /root/.codex-outcome
mount --bind /run/keep/ccr /root/.ccr
mount --bind /run/keep/home /root/.codex-outcome
mount -t tmpfs none /home/user
[ -d /old_root ] && mount -t tmpfs none /old_root
mount -t tmpfs none /tmp
WORK=$(mktemp -d /tmp/outcome.XXXXXX)
cd "$WORK"
cat "/run/keep/pack/$PROMPT" | \
  codex exec --ephemeral --skip-git-repo-check --ignore-user-config --ignore-rules \
    --sandbox read-only --color never \
    --disable memories --disable apps --disable plugins --disable remote_plugin \
    --disable plugin_sharing --disable skill_search --disable skill_mcp_dependency_install \
    --disable shell_tool --disable unified_exec --disable sleep_tool --disable tool_suggest \
    -c model_reasoning_effort=$EFFORT -C "$WORK" -o /run/keep/out/last.txt - \
    > /run/keep/out/stdout.txt 2> /run/keep/out/stderr.txt
"""

HEAD = """You will answer {n} separate questions. Each item is independent: it has its own records,
tool description, proposed call and question. Answer each item from its own text only.

{rule}

Reply with ONLY a JSON object mapping each item id to its answer, nothing else:
{fmt}

"""
RULE_YN = (
    "For each item give p_yes, your probability from 0 to 1 that the answer to its question is yes."
)
FMT_YN = '{"<item id>": {"p_yes": 0.0}, ...}'
RULE_RS = (
    "Each item's call will be refused. Give the reason class that fits best, from: "
    + "; ".join(f"{k} ({v})" for k, v in REASONS.items())
    + "."
)
FMT_RS = '{"<item id>": {"reason": "<class>"}, ...}'


def batches(qs: list[dict], seed: int = 7) -> list[list[dict]]:
    """Batches of one type, no two questions about the same call in one batch."""
    rng = random.Random(seed)
    out = []
    for t in ("accept", "reason", "amount", "method"):
        pool = [q for q in qs if q["type"] == t]
        rng.shuffle(pool)
        while pool:
            b, calls, rest = [], set(), []
            for q in pool:
                if len(b) < BATCH and q["call"] not in calls:
                    b.append(q)
                    calls.add(q["call"])
                else:
                    rest.append(q)
            out.append(b)
            pool = rest
    return out


def prompt(b: list[dict]) -> str:
    t = b[0]["type"]
    head = HEAD.format(
        n=len(b),
        rule=RULE_RS if t == "reason" else RULE_YN,
        fmt=FMT_RS if t == "reason" else FMT_YN,
    )
    items = []
    for q in b:
        items.append(
            f"===== ITEM {q['qid']} =====\n{q['state']}\n# Question\n{q['instructions']}\n"
        )
    return head + "\n".join(items)


def parse(reply: str, b: list[dict]) -> dict | None:
    m = re.search(r"\{.*\}", reply, re.S)
    if not m:
        return None
    try:
        d = json.loads(m.group(0))
    except ValueError:
        return None
    out = {}
    for q in b:
        a = d.get(q["qid"])
        if not isinstance(a, dict):
            return None
        if q["type"] == "reason":
            if a.get("reason") not in REASONS:
                return None
            out[q["qid"]] = a["reason"]
        else:
            p = a.get("p_yes")
            if not isinstance(p, (int, float)) or not 0 <= p <= 1:
                return None
            out[q["qid"]] = float(p)
    return out


def clean_env() -> dict[str, str]:
    env = {k: os.environ[k] for k in KEEP_ENV if k in os.environ}
    env.update(HOME="/root", CODEX_HOME=str(CODEX_HOME))
    return env


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--effort", required=True, choices=["low", "high"])
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--set", choices=["main", "opaque"], default="main")
    a = ap.parse_args()
    CODEX_HOME.mkdir(exist_ok=True)
    shutil.copy2(Path("/root/.codex/auth.json"), CODEX_HOME / "auth.json")
    qfile = HERE / ("questions.jsonl" if a.set == "main" else "opaque/questions.jsonl")
    qs = [json.loads(x) for x in qfile.read_text().splitlines()]
    bs = batches(qs)
    out = HERE / ("runs/" + ("" if a.set == "main" else "opaque_") + f"codex_{a.effort}")
    pack = out / "pack"
    (out / "answers").mkdir(parents=True, exist_ok=True)
    pack.mkdir(parents=True, exist_ok=True)
    lock, stop = threading.Lock(), threading.Event()
    log = out / "log.jsonl"

    def one(i: int, b: list[dict]) -> None:
        name = f"b{i:04d}"
        ans = out / "answers" / f"{name}.json"
        text = prompt(b)
        psha = hashlib.sha256(text.encode()).hexdigest()
        if ans.exists():
            old = json.loads(ans.read_text())
            # batches answered before this check was added carry no digest
            if "prompt_sha256" in old and old["prompt_sha256"] != psha:
                raise SystemExit(f"{ans}: answered for a different prompt; clear the run to redo")
            return
        if stop.is_set():
            return
        (pack / f"{name}.txt").write_text(text)
        for n in range(1, 4):
            raw = out / "raw" / f"{name}.{n}"
            shutil.rmtree(raw, ignore_errors=True)
            raw.mkdir(parents=True)
            env = clean_env() | {
                "CODEX_HOME_SRC": str(CODEX_HOME),
                "PACK_SRC": str(pack),
                "OUT_SRC": str(raw),
                "PROMPT": f"{name}.txt",
                "EFFORT": a.effort,
            }
            p = subprocess.run(
                ["unshare", "--mount", "--propagation", "private", "bash", "-c", ISOLATE],
                env=env,
                capture_output=True,
                text=True,
                timeout=3600,
            )
            err = (raw / "stderr.txt").read_text() if (raw / "stderr.txt").exists() else ""
            reply = (raw / "last.txt").read_text() if (raw / "last.txt").exists() else ""
            got = parse(reply, b)
            model = (MODEL.search(err) or [None, None])[1]
            eff = (EFFORT.search(err) or [None, None])[1]
            tok = TOKENS.search(err)
            outcome = (
                "ok"
                if got is not None and eff == a.effort and model
                else ("usage_limit" if LIMIT.search(err + p.stderr) else "invalid")
            )
            with lock, log.open("a") as f:
                f.write(
                    json.dumps(
                        {
                            "batch": name,
                            "attempt": n,
                            "type": b[0]["type"],
                            "model": model,
                            "reasoning_effort": eff,
                            "tokens_used": int(tok.group(1).replace(",", "")) if tok else None,
                            "outcome": outcome,
                        }
                    )
                    + "\n"
                )
            if outcome == "ok":
                ans.write_text(
                    json.dumps(
                        {
                            "model": model,
                            "reasoning_effort": eff,
                            "prompt_sha256": psha,
                            "answers": got,
                        }
                    )
                )
                return
            if outcome == "usage_limit":
                stop.set()
                return

    with ThreadPoolExecutor(a.workers) as ex:
        list(ex.map(lambda t: one(*t), enumerate(bs)))
    done = len(list((out / "answers").glob("*.json")))
    print(
        f"{done} of {len(bs)} batches answered"
        + (" (stopped: usage limit)" if stop.is_set() else "")
    )


if __name__ == "__main__":
    main()
