#!/bin/sh
# From the repository root. Build the reviewed library in an isolated directory.
set -eu
here="$PWD/$(dirname "$0")"
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
toolchain=$(cat lean/lean-toolchain)
tmp=$(mktemp -d)
trap 'rm -f "$tmp/Midpoint.lean" "$tmp/Midpoint.olean"; rmdir "$tmp"' EXIT
git show "27305dbe9de308ef517c17b7137cecea7ae875ff:programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-two/Midpoint.lean" > "$tmp/Midpoint.lean"
export LEAN_PATH="$tmp:$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
cd "$tmp"
"$HOME/.elan/bin/lean" +"$toolchain" -j 2 --trust=0 -DwarningAsError=true -o Midpoint.olean Midpoint.lean
for name in Direction Returns Costs
do
    "$HOME/.elan/bin/lean" +"$toolchain" -j 2 --trust=0 -DwarningAsError=true "$here/$name.lean"
done
