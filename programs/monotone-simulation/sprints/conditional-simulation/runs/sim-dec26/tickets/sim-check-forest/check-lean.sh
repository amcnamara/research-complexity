#!/bin/sh
# Run from the repository root with a built Mathlib project as argument.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
project=$(cd "$1" && pwd)
parent=e0eab7b0245dc0f7007da7379069730883efddb1:programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/Plant.lean
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
tmp=$(mktemp -d)
trap 'rm -f "$tmp/Plant.lean" && rmdir "$tmp"' EXIT
git show "$parent" >"$tmp/Plant.lean"
test "$(shasum -a 256 "$tmp/Plant.lean" | cut -d' ' -f1)" = d04214833fa50edd3826146c54a37f7ccfbe844c087fd568289fb2553e05b08d
LEAN_PATH=$(printf '%s:' "$project"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH
cd lean
compiler="$HOME/.elan/bin/lean"
"$compiler" --version
for source in "$tmp/Plant.lean" "$dir/Count.lean" "$dir/Band.lean"
do
    "$compiler" --trust=0 -DwarningAsError=true "$source"
done
