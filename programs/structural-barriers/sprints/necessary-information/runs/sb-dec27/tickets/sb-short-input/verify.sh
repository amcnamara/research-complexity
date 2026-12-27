#!/bin/sh
# Run from the repository root with a built Mathlib tree at the pinned revision.
set -eu
here=$(dirname "$0")
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
tickets=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets
git show "558727e7d40f1b3c4dd4248b03ce48a6d1459e49:$tickets/sb-check-coins/Choice.lean" > "$tmp/Choice.lean"
for src in Charge Lists; do
    git show "184f5ea895a9a29d61ac4beb6ad51626dd0818c5:$tickets/sb-mixed/$src.lean" > "$tmp/$src.lean"
done
export LEAN_PATH="$tmp:$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
run_lean() {
    "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$@"
}
(cd "$here" && run_lean -o "$tmp/PairViews.olean" PairViews.lean && run_lean Step.lean)
(cd "$tmp" && run_lean Charge.lean && run_lean -o Choice.olean Choice.lean && run_lean Lists.lean)
