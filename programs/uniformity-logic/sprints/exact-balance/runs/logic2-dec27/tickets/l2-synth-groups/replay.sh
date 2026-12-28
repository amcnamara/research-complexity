#!/bin/bash
# From the repository root with the pinned prebuilt math packages.
set -o pipefail
here=$(dirname "$0")
set -eu
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
leanChecked() { "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$@"; }

prev=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-center
pin=d13218b8196cb20c058d86a8e760588f893aba67
for name in replay.sh reference.md reference.py Filter.lean limits.md controls.py Charges.lean checks.md; do
    git show "$pin:$prev/$name" | cmp - "$prev/$name"
done
bash "$prev/replay.sh"
for name in Scores Threshold Slots; do
    leanChecked "$here/$name.lean"
done
for name in pairs threshold slots; do
    python3 -B "$here/$name.py"
done
node graph/github_math.cjs "$here"/*.md
