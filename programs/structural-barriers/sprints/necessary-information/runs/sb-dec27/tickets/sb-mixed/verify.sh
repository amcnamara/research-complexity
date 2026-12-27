#!/bin/sh
# Run from the repository root with a matching built Lake package tree.
set -eu
here=$(dirname "$0")
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
pin=558727e7d40f1b3c4dd4248b03ce48a6d1459e49
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git show "$pin:programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean" > "$tmp/Choice.lean"
export LEAN_PATH="$tmp:$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
run_lean() {
    "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$@"
}
run_lean "$here/Charge.lean"
(cd "$tmp" && run_lean -o Choice.olean Choice.lean)
run_lean "$here/Lists.lean"
