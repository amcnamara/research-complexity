#!/bin/bash
# Run from the checkout root. Use the prebuilt Lean package tree.
set -euo pipefail
here=$(dirname "$0")
run=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27
orig=ce95def685f5d7ef3024b7820ce0227553828c7f
gain=d825d8a8ba7e94fe1e11e33d31761562fd35c94e
move=580b46987362ac889bc73eadc48b04d1c20780f6
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)

checkLeanInput() {
    "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -j1 -DwarningAsError=true --stdin
}

python3 --version
"$HOME/.elan/bin/lean" +"$toolchain" --version
for f in gate readout limit; do
    python3 -B "$here/$f.py"
done
for f in Gate Readout Limit; do
    checkLeanInput < "$here/$f.lean"
done

# Earlier finite controls and inequalities from the exact cited bytes.
for f in amplify decode; do
    git show "$orig:$run/tickets/l2-clock-moving/$f.py" | python3 -B -
done
git show "$move:$run/tickets/l2-clock-moving/prefix.py" | python3 -B -
for f in Amplify Decode; do
    git show "$orig:$run/tickets/l2-clock-moving/$f.lean" | checkLeanInput
done
git show "$gain:$run/reports/PanelGain.lean" | checkLeanInput
git show "$move:$run/tickets/l2-clock-moving/Prefix.lean" | checkLeanInput
node graph/github_math.cjs "$here"/*.md
