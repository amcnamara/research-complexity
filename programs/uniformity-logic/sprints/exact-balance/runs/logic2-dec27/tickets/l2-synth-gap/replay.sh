#!/bin/bash
# From the checkout root. MATH_PACKAGES can point at a prebuilt Lake packages directory.
set -o pipefail
here=$(dirname "$0")
set -eu
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
leanChecked() { "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$@"; }

prev=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports
pin=1cdac24eab0725851694b3b35a6b4fc1fa217e88
for name in OneDeadline.lean one_deadline.py; do
    git show "$pin:$prev/$name" | cmp - "$prev/$name"
done
leanChecked --version
leanChecked "$prev/OneDeadline.lean"
for name in Rows Walk Edits; do
    leanChecked "$here/$name.lean"
done
python3 -B "$prev/one_deadline.py"
python3 -B "$here/rows.py"
python3 -B "$here/walk.py"
python3 -B "$here/edits.py"
node graph/github_math.cjs "$here"/*.md
