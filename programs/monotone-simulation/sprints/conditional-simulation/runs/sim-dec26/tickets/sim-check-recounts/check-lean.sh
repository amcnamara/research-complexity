#!/bin/sh
# Run at the checkout root with a built Mathlib project as argument.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
project=$(cd "$1" && pwd)
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(cat "$project/lean-toolchain")" = leanprover/lean4:v4.19.0
test "$(cat lean/lean-toolchain)" = leanprover/lean4:v4.19.0
tmp=$(mktemp -d)
trap 'rm -f "$tmp/Order.lean" "$tmp/Transfer.lean" "$tmp/Placement.lean" && rmdir "$tmp"' EXIT
rev=c01083864c2ef47f01b1296ad5b4d947a06001d7
parent=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior
check_parent() {
    git show "$rev:$parent/$1.lean" > "$tmp/$1.lean"
    test "$(shasum -a 256 "$tmp/$1.lean" | cut -d' ' -f1)" = "$2"
}
check_parent Order eda1fa85f9155f283f35d1db8dceda3630ddf6223f9f552e1b51cbcbcd32e56f
check_parent Transfer 6c0c940800e271ba23891fd66878c6a71d81c0f460cf618ef7d5411ebbf28e2f
check_parent Placement d3f2657987ee47b58e9d65dee957006e18a0ca8515914e4a9c5dfb244f9c11b8
LEAN_PATH=$(printf '%s:' "$project"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH
cd lean
compiler="$HOME/.elan/bin/lean"
"$compiler" --version
for file in "$tmp/Order.lean" "$tmp/Transfer.lean" "$tmp/Placement.lean" "$dir/Separation.lean"
do
    "$compiler" --trust=0 -DwarningAsError=true "$file"
done
