#!/usr/bin/env bash
# Usage: codex_call.sh LABEL PROMPT_FILE [--search] [FILES_OR_DIRS...]
# Runs one Codex CLI call (default model, read-only sandbox) in a fresh temp dir holding only the
# given files, inside a mount namespace that hides the repository, the moderator's scratchpad and
# the Claude session files, so the call can read only its own folder (and its own login).
# Saves the prompt and the reply verbatim under log/. Counts calls in log/codex_count (cap 60),
# only after the inputs are staged. Inputs must exist first (the run_codex_*.sh runners check).
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
LABEL="$1"; PROMPT="$2"; shift 2
SEARCH=()
if [ "${1:-}" = "--search" ]; then SEARCH=(--search); shift; fi
[ -f "$PROMPT" ] || { echo "missing prompt: $PROMPT" >&2; exit 4; }
for a in "$@"; do [ -e "$a" ] || { echo "missing input: $a" >&2; exit 4; }; done
# The isolation helper is copied outside /home/user, since it hides /home/user itself.
ISO="$(mktemp /tmp/.isolate-XXXXXX)"; cp "$HERE/tools/isolate_exec.sh" "$ISO"; chmod +x "$ISO"
# Check the isolation works before a call slot is spent.
WD="$(mktemp -d /tmp/idea-loop-XXXXXX)"
unshare -m -p --fork --mount-proc --propagation private "$ISO" "$WD" bash -c \
  '[ -z "$(ls -A /home)" ] && [ "$(ls -A "$CODEX_HOME")" = auth.json ] && [ "$(ls -A /root | tr "\n" " ")" = ".ccr .codex-clean " ] && [ "$(ls -A /tmp)" = "$(basename "$0")" ] && [ "$PWD" = "$0" ] && [ "$(ls /proc | grep -c "^[0-9]")" -lt 5 ]' "$WD" \
  || { rm -rf -- "$ISO" "$WD"; echo "isolation check failed; no call made" >&2; exit 5; }
trap 'rm -rf -- "$WD" "$ISO"' EXIT
for f in "$@"; do cp -r "$f" "$WD/"; done
exec 9>"$HERE/log/.codex_count.lock"; flock 9
N=$(( $(cat "$HERE/log/codex_count" 2>/dev/null || echo 0) + 1 ))
if [ "$N" -gt 60 ]; then echo "Codex cap reached" >&2; exit 3; fi
echo "$N" > "$HERE/log/codex_count"
flock -u 9
ID=$(printf "codex_%03d_%s" "$N" "$LABEL")
cp "$PROMPT" "$HERE/log/$ID.prompt.md"
{ echo "files given: $(cd "$WD" && find . -type f | sort | tr '\n' ' ')"; echo "flags: ${SEARCH[*]:-none}"; echo "isolation: mount namespace (tools/isolate_exec.sh); visible: its temp folder, a clean CODEX_HOME holding only auth.json, the proxy CA certs read-only, system dirs, its own processes only; hidden: all of /home, the rest of /tmp (other calls, the moderator scratchpad), the rest of /root"; } > "$HERE/log/$ID.meta"
set +e
unshare -m -p --fork --mount-proc --propagation private "$ISO" "$WD" codex "${SEARCH[@]}" exec --skip-git-repo-check --sandbox read-only --ephemeral -C "$WD" \
  -o "$WD/.reply.md" - < "$PROMPT" > "$HERE/log/$ID.stdout.txt" 2> "$HERE/log/$ID.stderr.txt"
RC=$?
set -e
cp "$WD/.reply.md" "$HERE/log/$ID.reply.md" 2>/dev/null || : > "$HERE/log/$ID.reply.md"
echo "exit: $RC" >> "$HERE/log/$ID.meta"
grep -m1 -i "^model:" "$HERE/log/$ID.stderr.txt" >> "$HERE/log/$ID.meta" 2>/dev/null || true
echo "$ID rc=$RC"
exit "$RC"
