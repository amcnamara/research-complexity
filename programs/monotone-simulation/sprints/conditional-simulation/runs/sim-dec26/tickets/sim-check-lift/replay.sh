#!/bin/sh
# From the checkout root use sh path/to/replay.sh ../math.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
packages=$(cd "$1/.lake/packages" && pwd)
want=c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(git -C "$packages/mathlib" rev-parse HEAD)" = "$want"
test "$(cat "$1/lean-toolchain")" = leanprover/lean4:v4.19.0
test "$(cat lean/lean-toolchain)" = leanprover/lean4:v4.19.0
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/*.lean "$tmp"/*.olean "$tmp"/*.py && rmdir "$tmp"' EXIT
rev=7bc0a89a223ed35823f8328540683ca382bbe0e3
parent=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-laws
pinned_file() {
    git show "$rev:$parent/$1" > "$tmp/$1"
    test "$(shasum -a 256 "$tmp/$1" | cut -d' ' -f1)" = "$2"
}
pinned_file Prefix.lean 70a582b5c1d8dab0b4b717d8dddf6c10707f690dc4888cbe918374c8e54a3554
pinned_file Mass.lean 65ce74b378025a153ed1359b7249819e1aa05df4360bf9ff25d802dfdfe6fc2f
pinned_file projection.py 6b06a4f4cf624cd9c91a405027f9e775f10fb48545ff5b4fa8145cfd70e8adf9
python3 -B "$tmp/projection.py"
export LEAN_PATH="$tmp:$(printf '%s:' "$packages"/*/.lake/build/lib/lean)"
cd lean
compiler="$HOME/.elan/bin/lean"
"$compiler" --version
check_module() {
    for dep in $(sed -n 's/^import Mathlib\.//p' "$1/$2.lean" | tr . /)
    do
        test -f "$packages/mathlib/.lake/build/lib/lean/Mathlib/$dep.olean"
    done
    "$compiler" --trust=0 -DwarningAsError=true --root="$1" -o "$tmp/$2.olean" "$1/$2.lean"
}
check_module "$tmp" Prefix
check_module "$tmp" Mass
for file in Slice Blocks Seed Move Cover
do
    check_module "$dir" "$file"
done
test "$(git -C "$packages/mathlib" rev-parse HEAD)" = "$want"
