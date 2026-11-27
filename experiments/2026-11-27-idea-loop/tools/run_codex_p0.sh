#!/usr/bin/env bash
# Side B, phase 0: one Codex call per batch, three at a time.
cd "$(dirname "$0")/.."
# stage/ is git-ignored: it is built by the moderator before each phase (see README.md)
run(){ B=$1; [ -d "stage/p0_$B" ] || { echo "stage/p0_$B missing" >&2; return 4; }; S=""; case $B in B3|B4|B5|B6) S=--search;; esac
  # the call script copies the staged files into a fresh temp dir
  tools/codex_call.sh "p0_$B" "prompts/p0_$B.md" $S stage/p0_$B/* ; }
for B in B1 B2 B3 B4 B5 B6; do [ -d "stage/p0_$B" ] || { echo "stage/p0_$B missing; nothing launched" >&2; exit 4; }; done
export -f run
printf "%s\n" B1 B2 B3 B4 B5 B6 | xargs -P 3 -I{} bash -c 'run {}'
