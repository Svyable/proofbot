#!/usr/bin/env bash
# bump_fc_pin.sh - move lean/ to a newer google-deepmind/formal-conjectures commit.
#
# Usage: scripts/bump_fc_pin.sh [<commit-sha>]     (default: current upstream main)
#
# Steps: resolve the commit, copy upstream's lean-toolchain at that commit (formal-conjectures
# and its Mathlib must share one toolchain), rewrite `rev` in lean/lakefile.toml, run
# `lake update formal_conjectures` (which also pulls Mathlib's olean cache), rebuild, and
# re-run check_draft.sh on every draft. Review the diff of lean/lakefile.toml,
# lean/lean-toolchain and lean/lake-manifest.json, then commit them together.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PATH="$HOME/.elan/bin:$PATH"
REPO=google-deepmind/formal-conjectures
SHA="${1:-$(gh api "repos/$REPO/commits/main" --jq .sha)}"
SHA="$(gh api "repos/$REPO/commits/$SHA" --jq .sha)"
TC="$(gh api "repos/$REPO/contents/lean-toolchain?ref=$SHA" --jq .content | base64 -d | tr -d '\n')"
OLD="$(sed -n 's/^rev = "\(.*\)"/\1/p' "$ROOT/lean/lakefile.toml")"
echo "formal-conjectures pin: ${OLD:0:12} -> ${SHA:0:12}  (toolchain $TC)"
sed -i "s/^rev = \".*\"/rev = \"$SHA\"/" "$ROOT/lean/lakefile.toml"
echo "$TC" > "$ROOT/lean/lean-toolchain"
cd "$ROOT/lean"
lake update formal_conjectures
lake build
cd "$ROOT"
shopt -s nullglob globstar
fail=0
for f in drafts/formal-conjectures/**/*.lean templates/lean/FormalConjecturesProblem.lean; do
  scripts/check_draft.sh "$f" > /dev/null || fail=1
done
scripts/check_draft.sh --mode fp templates/lean/FormalPapersWork.lean > /dev/null || fail=1
git -C "$ROOT" --no-pager diff --stat -- lean/
[[ $fail -eq 0 ]] && echo "all drafts pass at ${SHA:0:12}" || { echo "some drafts fail at ${SHA:0:12}; fix before committing the bump"; exit 1; }
