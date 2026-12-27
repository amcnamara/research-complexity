#!/bin/bash
# Run inside the checkout with the project's pinned Lean and Mathlib builds.
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
root="$(git -C "$src" rev-parse --show-toplevel)"
packages="${LEAN_PACKAGES:-$HOME/Workspace/math/.lake/packages}"
lean_bin="${LEAN_BIN:-$HOME/.elan/bin/lean}"
cd "$root/lean"
export LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)"
"$lean_bin" --version
git -C "$packages/mathlib" rev-parse HEAD
"$lean_bin" --trust=0 -DwarningAsError=true --root="$src" "$src/Extension.lean"
python3 -B "$src/checks.py"
cd "$root"
node graph/github_math.cjs "$src"/*.md
