#!/bin/bash
# From any directory in a checkout with the pinned Lean tools and built Mathlib.
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
root="$(git -C "$src" rev-parse --show-toplevel)"
packages="${LEAN_PACKAGES:-$HOME/Workspace/math/.lake/packages}"
compiler="${LEAN_BIN:-$HOME/.elan/bin/lean}"
cd "$root/lean"
export LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)"
"$compiler" --version
mathlib="$(git -C "$packages/mathlib" rev-parse HEAD)"
printf 'Mathlib %s\n' "$mathlib"
test "$mathlib" = c44e0c8ee63ca166450922a373c7409c5d26b00b
"$compiler" -j 2 --trust=0 -DwarningAsError=true --root="$src" "$src/Trim.lean"
cd "$root"
python3 -B "$src/trim_checks.py"
python3 -B "$src/checks.py"
node graph/github_math.cjs "$src"/*.md
