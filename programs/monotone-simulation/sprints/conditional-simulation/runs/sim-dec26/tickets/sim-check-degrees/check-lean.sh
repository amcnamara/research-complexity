#!/bin/sh
# From the repository root supply the path of a built Mathlib project.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
project=$(cd "$1" && pwd)
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(cat "$project/lean-toolchain")" = leanprover/lean4:v4.19.0
tmp=$(mktemp -d)
trap 'rm -f "$tmp/Spread.lean" && rmdir "$tmp"' EXIT
git show e8c419eeb943b61ddfd4011765430f28010aa9d0:programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/Spread.lean > "$tmp/Spread.lean"
test "$(shasum -a 256 "$tmp/Spread.lean" | cut -d' ' -f1)" = 416a1d723973844d86f84f4d821df900f8151dec217e17c476be86a93cfa7f3a
LEAN_PATH=$(printf '%s:' "$project"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH
cd lean
compiler="$HOME/.elan/bin/lean"
"$compiler" --version
for file in "$tmp/Spread.lean" "$dir/Transport.lean"
do
    "$compiler" --trust=0 -DwarningAsError=true "$file"
done
