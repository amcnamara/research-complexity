#!/usr/bin/env bash
# Run with bash. Never writes a Lean object into the ticket.
set -euo pipefail
ticket=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$ticket" rev-parse --show-toplevel)
for script in finite masks phases; do
  python3 -B "$ticket/$script.py"
done
node "$root/graph/github_math.cjs" "$ticket/"*.md
cd "$root/lean"
for path in "${MATH_PROJECT:-"$root/../math"}"/.lake/packages/*/.lake/build/lib/lean; do
  if test -d "$path"; then
    export LEAN_PATH="${LEAN_PATH:+$LEAN_PATH:}$path"
  fi
done
lean="${LEAN:-"$HOME/.elan/bin/lean"}"
"$lean" --version
for file in Witness Append Trim Neighborhood; do
  "$lean" --trust=0 -DwarningAsError=true --root="$ticket" "$ticket/$file.lean"
done
