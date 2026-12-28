#!/bin/bash
# Run from the checkout root with the prebuilt Lake packages.
set -o pipefail
here=$(dirname "$0")
set -eu
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
leanChecked() { "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$@"; }

prev=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes
pin=154f91afabab042daaec4f257fbf2975220bcb7b
for name in replay.sh classes.md ceiling.md lines.md checks.md classes.py lines.py ceiling.py \
            Signatures.lean Mixing.lean Correction.lean Ceiling.lean; do
    git show "$pin:$prev/$name" | cmp - "$prev/$name"
done
bash "$prev/replay.sh"

for name in Traces Omissions Gate; do
    leanChecked "$here/$name.lean"
done
python3 -B "$here/entropy.py"
python3 -B "$here/separation.py"
node graph/github_math.cjs "$here"/*.md
