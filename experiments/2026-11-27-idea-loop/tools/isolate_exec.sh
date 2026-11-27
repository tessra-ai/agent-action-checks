#!/usr/bin/env bash
# Run a command (inside `unshare -m -p --fork --mount-proc`) with an allowlisted view of the disk
# and its own process view. Usage: isolate_exec.sh WORKDIR COMMAND...
# - /root is an empty tmpfs except: CODEX_HOME, a fresh folder holding only the login file
#   (auth.json, bind-mounted so token refreshes write through), and /root/.ccr read-only (the
#   outbound proxy's public CA certificates, needed for TLS).
# - /tmp is an empty tmpfs holding only WORKDIR; all of /home (the repository, and both agents'
#   home directories) is hidden. The process view is private (new PID namespace with its own /proc).
set -euo pipefail
WD="$1"; shift
K=$(mktemp -d /run/isolate-keep-XXXXXX)   # unique per call: every call is PID 1 in its namespace
mkdir -p "$K/wd" "$K/auth" "$K/ccr"; touch "$K/auth/auth.json"
mount --bind "$WD" "$K/wd"
mount --bind /root/.codex/auth.json "$K/auth/auth.json"
mount --bind /root/.ccr "$K/ccr"
mount -t tmpfs none /root
mkdir -p /root/.codex-clean /root/.ccr; touch /root/.codex-clean/auth.json
mount --bind "$K/auth/auth.json" /root/.codex-clean/auth.json
mount --bind "$K/ccr" /root/.ccr
mount -o remount,bind,ro /root/.ccr
mount -t tmpfs none /tmp
mkdir -p "$WD"
mount --bind "$K/wd" "$WD"
umount "$K/wd" "$K/auth/auth.json" "$K/ccr"; rm -rf "$K"
mount -t tmpfs none /home   # every home: the repository, and the other side's session files
export CODEX_HOME=/root/.codex-clean HOME=/root
cd "$WD"
exec "$@"
