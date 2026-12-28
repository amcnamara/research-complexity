#!/bin/bash
# From the repository root. Use a prebuilt package directory as in the preceding ticket.
set -o pipefail
here=$(dirname "$0")
set -eu
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
leanChecked() { "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$@"; }

prev=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap
pin=e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c
for name in replay.sh Rows.lean Walk.lean Edits.lean rows.py walk.py edits.py rows.md powers.md obstruction.md; do
    git show "$pin:$prev/$name" | cmp - "$prev/$name"
done
bash "$prev/replay.sh"

leanChecked "$here/Filter.lean"
leanChecked "$here/Charges.lean"
python3 -B "$here/reference.py"
python3 -B "$here/controls.py"
node graph/github_math.cjs "$here"/*.md
