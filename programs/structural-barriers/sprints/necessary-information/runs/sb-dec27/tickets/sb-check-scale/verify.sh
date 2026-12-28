#!/bin/sh
# MATH_PACKAGES can specify a different directory of prebuilt Lake packages.
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$(git -C "$here" rev-parse --show-toplevel)"
python3 -B "$here/controls.py"
node graph/github_math.cjs "$here"/*.md
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for name in Side.lean
do
    "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/$name"
done
