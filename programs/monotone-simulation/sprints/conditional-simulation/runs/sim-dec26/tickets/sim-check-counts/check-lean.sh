#!/bin/sh
# From the repository root supply the path of a built Mathlib project.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
project=$(cd "$1" && pwd)
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(cat "$project/lean-toolchain")" = leanprover/lean4:v4.19.0
tmp=$(mktemp -d)
trap 'rm -f "$tmp/Score.lean" && rmdir "$tmp"' EXIT
git show f317360fbcbf746bfb0ccd82abd9e96da436311c:programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/Score.lean > "$tmp/Score.lean"
test "$(shasum -a 256 "$tmp/Score.lean" | cut -d' ' -f1)" = cc9e4d2cbde2e2f601030b5119478f056d2f4b6eab2c8f9e78161f5450cba6cd
LEAN_PATH=$(printf '%s:' "$project"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH
cd lean
compiler="$HOME/.elan/bin/lean"
"$compiler" --version
for file in "$tmp/Score.lean" "$dir/Domination.lean"
do
    "$compiler" --trust=0 -DwarningAsError=true "$file"
done
