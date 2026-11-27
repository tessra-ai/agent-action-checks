#!/usr/bin/env bash
# Merge the two teams' maps without editing (side by side, labelled), then stage Round 1.
set -euo pipefail
cd "$(dirname "$0")/.."
A=map/side_A_map.md; B=map/side_B_map.md
for f in "$A" "$B" map/moderator_counts.md inputs/private/brief_no_directions.md inputs/post.md inputs/prior_work.md inputs/results; do
  [ -e "$f" ] || { echo "missing input: $f (nothing staged)" >&2; exit 4; }
done
{
  echo "# Merged research map (Phase 0)"
  echo
  echo "Two teams built these maps independently from the same instructions. The moderator has"
  echo "not edited either one: Team A's map follows in full, then Team B's map in full. Where they"
  echo "disagree (a read status, a number, whether something is an open problem), both versions"
  echo "stand. Source IDs are each team's own: \"A:\" before an ID means Team A's map, \"B:\" Team B's."
  echo
  cat map/moderator_counts.md
  echo
  echo "---"
  echo
  echo "# TEAM A MAP"
  echo
  cat "$A"
  echo
  echo "---"
  echo
  echo "# TEAM B MAP"
  echo
  cat "$B"
} > map/merged_map.md
for S in A B; do
  d=stage/r1_$S; rm -rf "$d"; mkdir -p "$d"
  cp map/merged_map.md "$d/research_map.md"
  cp inputs/private/brief_no_directions.md "$d/brief.md"
  cp inputs/post.md inputs/prior_work.md "$d/"
  cp -r inputs/results "$d/"
done
echo staged
