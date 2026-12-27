#!/bin/sh
# Run with sh from the repository root. Set MATH_PACKAGES to a warm Lake packages directory.
set -eu
here=$(dirname "$0")
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
pin=558727e7d40f1b3c4dd4248b03ce48a6d1459e49
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
git show "$pin:programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean" > "$scratch/Choice.lean"
export LEAN_PATH="$scratch:$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
run_lean() {
    "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$@"
}
(cd "$scratch" && run_lean -o Choice.olean Choice.lean)
run_lean "$here/Sampling.lean"
run_lean "$here/Counter.lean"
