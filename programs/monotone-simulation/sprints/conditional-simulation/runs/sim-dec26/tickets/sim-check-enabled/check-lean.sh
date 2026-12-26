#!/bin/sh
# Run from the checkout root with a built Mathlib project as argument.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
project=$(cd "$1" && pwd)
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(cat "$project/lean-toolchain")" = leanprover/lean4:v4.19.0
test "$(cat lean/lean-toolchain)" = leanprover/lean4:v4.19.0
tmp=$(mktemp -d)
trap 'rm -f "$tmp/Placement.lean" && rmdir "$tmp"' EXIT
git show b4568f3ae41cb877f97d1876fcbdb9859b3e0bb2:programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/Placement.lean > "$tmp/Placement.lean"
test "$(shasum -a 256 "$tmp/Placement.lean" | cut -d' ' -f1)" = d3f2657987ee47b58e9d65dee957006e18a0ca8515914e4a9c5dfb244f9c11b8
LEAN_PATH=$(printf '%s:' "$project"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH
cd lean
compiler="$HOME/.elan/bin/lean"
"$compiler" --version
for file in "$tmp/Placement.lean" "$dir/Counter.lean" "$dir/Cells.lean"
do
    "$compiler" --trust=0 -DwarningAsError=true "$file"
done
