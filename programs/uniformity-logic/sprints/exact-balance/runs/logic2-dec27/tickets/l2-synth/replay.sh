#!/bin/sh
# Run from the repository root. No generated files are needed in the ticket directory.
set -eu
here=$(dirname "$0")
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
"$HOME/.elan/bin/lean" +"$toolchain" --version
"$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$here/Cuts.lean"
python3 -B "$here/profile.py"
