#!/bin/bash
# Use the two published reference modules without writing into their directory.
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
root="$(git -C "$src" rev-parse --show-toplevel)"
release=4b97a4a662721f65f5d7e658a887d7d958346c74
base=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize
work="$(mktemp -d)"
trap 'rm -rf -- "$work"' EXIT
packages="${LEAN_PACKAGES:-$HOME/Workspace/math/.lake/packages}"
compiler="${LEAN_BIN:-$HOME/.elan/bin/lean}"
cd "$root/lean"
export LEAN_PATH="$work:$(printf '%s:' "$packages"/*/.lake/build/lib/lean)"
"$compiler" --version
test "$(git -C "$packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
for dep in Columns Rows; do
    git show "$release:$base/$dep.lean" > "$work/$dep.lean"
    "$compiler" -j 2 --trust=0 -DwarningAsError=true --root="$work" -o "$work/$dep.olean" "$work/$dep.lean"
done
"$compiler" -j 2 --trust=0 -DwarningAsError=true --root="$src" -o "$work/Cap.olean" "$src/Cap.lean"
"$compiler" -j 2 --trust=0 -DwarningAsError=true --root="$src" "$src/Chains.lean"
"$compiler" -j 2 --trust=0 -DwarningAsError=true --root="$src" "$src/Rates.lean"
cd "$root"
python3 -B "$src/controls.py"
python3 -B "$src/moments.py"
python3 -B "$src/blocks.py"
python3 -B "$src/linear_checks.py"
python3 -B "$src/likelihood.py"
python3 -B "$src/array_checks.py"
node graph/github_math.cjs "$src"/*.md
