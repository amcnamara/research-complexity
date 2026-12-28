#!/bin/bash
# Run from the repository root with the prebuilt Lake packages.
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
for name in replay.sh rows.md powers.md Rows.lean Walk.lean Edits.lean rows.py walk.py edits.py; do
    git show "$pin:$prev/$name" | cmp - "$prev/$name"
done
bash "$prev/replay.sh"

groups=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-groups
pin=e530fe9fbee73208319299afaa01d54546a4c43e
for name in threshold.py threshold.md slots.md pairs.md; do
    git show "$pin:$groups/$name" | cmp - "$groups/$name"
done
python3 -B "$groups/threshold.py"

for name in Signatures Mixing Correction Ceiling; do
    leanChecked "$here/$name.lean"
done
python3 -B "$here/classes.py"
python3 -B "$here/lines.py"
python3 -B "$here/ceiling.py"
node graph/github_math.cjs "$here"/*.md
