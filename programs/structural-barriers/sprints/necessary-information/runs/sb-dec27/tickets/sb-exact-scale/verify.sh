#!/bin/sh
# From the repository root. Use temporary files only for the Lean build.
set -eu
here="$PWD/$(dirname "$0")"
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
toolchain=$(cat lean/lean-toolchain)
tmp=$(mktemp -d)
clean_build() {
    for unit in Masks Omissions Menu Outside
    do
        rm -f "$tmp/$unit.lean" "$tmp/$unit.olean"
    done
    rmdir "$tmp"
}
trap clean_build EXIT
export LEAN_PATH="$tmp:$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
cd "$tmp"
for unit in Masks Omissions Menu Outside
do
    cp "$here/$unit.lean" "$unit.lean"
    "$HOME/.elan/bin/lean" +"$toolchain" -j 2 --trust=0 -DwarningAsError=true -o "$unit.olean" "$unit.lean"
done
