#!/bin/sh
# Run from the repository root, passing a built Mathlib project.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
project=$(cd "$1" && pwd)
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(cat "$project/lean-toolchain")" = leanprover/lean4:v4.19.0
tmp=$(mktemp -d)
trap 'rm -f "$tmp/Variation.lean" "$tmp/Shift.lean" && rmdir "$tmp"' EXIT
source_path=8d3ee12e341647d62f4f35c76e17dc33753bbc5d:programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-scattered
git show "$source_path/Variation.lean" > "$tmp/Variation.lean"
git show "$source_path/Shift.lean" > "$tmp/Shift.lean"
test "$(shasum -a 256 "$tmp/Variation.lean" | cut -d' ' -f1)" = 2e28abc8617c4e51b11e0f53e29ce6cb511c4e88a7d130118f07869f5e1f6a98
test "$(shasum -a 256 "$tmp/Shift.lean" | cut -d' ' -f1)" = 88bc6f4b11d47b760619e6895c90705b25575a3b999d0b5cae7bc55ac422a30f
LEAN_PATH=$(printf '%s:' "$project"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH
cd lean
compiler="$HOME/.elan/bin/lean"
"$compiler" --version
for file in "$tmp/Variation.lean" "$tmp/Shift.lean" "$dir/Exchange.lean"
do
    "$compiler" --trust=0 -DwarningAsError=true "$file"
done
