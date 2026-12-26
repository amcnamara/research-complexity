#!/bin/sh
# From the checkout root pass the path of a built Mathlib project.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
project=$(cd "$1" && pwd)
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(cat "$project/lean-toolchain")" = leanprover/lean4:v4.19.0
tmp=$(mktemp -d)
trap 'rm -f "$tmp/Pivots.lean" && rmdir "$tmp"' EXIT
git show f9795736e442d2361ec0815ded7a59bc8586b841:programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/Pivots.lean >"$tmp/Pivots.lean"
test "$(shasum -a 256 "$tmp/Pivots.lean" | cut -d' ' -f1)" = c39718504fef9b2beff0767d367d31e1c6183a64b34bb15e7224db45a3927524
LEAN_PATH=$(printf '%s:' "$project"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH
cd lean
compiler="$HOME/.elan/bin/lean"
"$compiler" --version
for file in "$tmp/Pivots.lean" "$dir/Hybrid.lean" "$dir/Slices.lean" "$dir/Marking.lean"
do
    "$compiler" --trust=0 -DwarningAsError=true "$file"
done
