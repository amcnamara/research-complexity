#!/bin/sh
# Run at the checkout root. Keep all build output in an isolated directory.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
packages=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
version=$(cat lean/lean-toolchain)
out=$(mktemp -d)
cleanup_growth_build() {
    for unit in Small Scores Packing Capital Selection
    do
        rm -f "$out/$unit.lean" "$out/$unit.olean"
    done
    rmdir "$out"
}
trap cleanup_growth_build EXIT
export LEAN_PATH="$out:$(find "$packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
cd "$out"
for unit in Small Scores Packing Capital Selection
do
    cp "$here/$unit.lean" "$unit.lean"
    "$HOME/.elan/bin/lean" +"$version" -j 2 --trust=0 -DwarningAsError=true -o "$unit.olean" "$unit.lean"
done
