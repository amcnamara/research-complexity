#!/bin/bash
# Run from the repository root with the mathlib build described in checks.md.
set -o pipefail
here=$(dirname "$0")
set -eu
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
leanChecked() { "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$@"; }

mass=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/count.py
balance=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/Balance.lean
git show 5effaeeb320312b3b11237d596c534cdbcafc388:"$mass" | cmp - "$mass"
git show 96da699cad6b69a26b11155aaf0a87ba2b5b401c:"$balance" | cmp - "$balance"

leanChecked --version
leanChecked "$balance"
leanChecked "$here/Moments.lean"
leanChecked "$here/Calibration.lean"
python3 -B "$here/moments.py"
python3 -B "$here/calibration.py"
node graph/github_math.cjs "$here"/*.md
