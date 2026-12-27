#!/bin/sh
# Run at the checkout root. Compile the exact test library from its pin.
set -eu
here="$PWD/$(dirname "$0")"
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
toolchain=$(cat lean/lean-toolchain)
tmp=$(mktemp -d)
trap 'rm -f "$tmp/ExactSplit.lean" "$tmp/ExactSplit.olean"; rmdir "$tmp"' EXIT
parent=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-labels
git show "a176998921c055660b4904145cffffa205a3b12b:$parent/Lift.lean" > "$tmp/ExactSplit.lean"
export LEAN_PATH="$tmp:$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
cd "$tmp"
"$HOME/.elan/bin/lean" +"$toolchain" -j 2 --trust=0 -DwarningAsError=true -o ExactSplit.olean ExactSplit.lean
"$HOME/.elan/bin/lean" +"$toolchain" -j 2 --trust=0 -DwarningAsError=true "$here/Transfer.lean"
"$HOME/.elan/bin/lean" +"$toolchain" -j 2 --trust=0 -DwarningAsError=true "$here/Price.lean"
