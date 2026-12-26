#!/bin/sh
# Run from the checkout root with the path to the built Mathlib project.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
project=$(cd "$1" && pwd)
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(cat "$project/lean-toolchain")" = leanprover/lean4:v4.19.0
test "$(cat lean/lean-toolchain)" = leanprover/lean4:v4.19.0
tmp=$(mktemp -d)
trap 'rm -f "$tmp/Lift.lean" && rmdir "$tmp"' EXIT
git show e5c53f63be1f7f5987bc9d8f6e6f4d0944030488:programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/Lift.lean > "$tmp/Lift.lean"
test "$(shasum -a 256 "$tmp/Lift.lean" | cut -d' ' -f1)" = 410dc4d3874a1d7bedc19ea5e2e2ee21a1183935f338de8d849f53d9ef3d1644
LEAN_PATH=$(printf '%s:' "$project"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH
cd lean
compiler="$HOME/.elan/bin/lean"
"$compiler" --version
for file in "$tmp/Lift.lean" "$dir/Records.lean"
do
    "$compiler" --trust=0 -DwarningAsError=true "$file"
done
