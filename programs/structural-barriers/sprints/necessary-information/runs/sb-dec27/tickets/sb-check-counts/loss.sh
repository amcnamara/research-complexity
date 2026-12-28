#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$(git -C "$here" rev-parse --show-toplevel)"
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
version=$(cat lean/lean-toolchain)
out=$(mktemp -d)
cleanup_counts() {
    rm -f "$out"/Tilt.lean "$out"/Tilt.olean "$out"/Loss.lean "$out"/Loss.olean
    rmdir "$out"
}
trap cleanup_counts EXIT
export LEAN_PATH="$out:$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
cp "$here"/Tilt.lean "$here"/Loss.lean "$out/"
cd "$out"
for unit in Tilt Loss
do
    "$HOME/.elan/bin/lean" +"$version" -j 2 --trust=0 -DwarningAsError=true -o "$unit.olean" "$unit.lean"
done
