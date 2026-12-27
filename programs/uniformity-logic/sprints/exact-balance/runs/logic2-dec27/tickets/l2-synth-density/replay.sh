#!/bin/bash
# Invoke with bash from the repository root. No generated files in this ticket.
set -o pipefail
here=$(dirname "$0")
set -eu
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
leanChecked() { "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$@"; }
leanChecked --version
prev=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide
rev=9b415c08615df37e88165c6129bac9bae40ccdfd
for name in addresses.py fields.py panels.py controls.py Pairs.lean; do
    git show "$rev:$prev/$name" | cmp - "$prev/$name"
done
leanChecked "$prev/Pairs.lean"
python3 -B "$prev/addresses.py"
leanChecked "$here/Tables.lean"
leanChecked "$here/Signed.lean"
python3 -B "$here/samples.py"
python3 -B "$here/signed.py"
node graph/github_math.cjs "$here"/*.md
