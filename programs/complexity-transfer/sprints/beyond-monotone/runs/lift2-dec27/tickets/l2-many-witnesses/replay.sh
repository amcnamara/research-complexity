#!/usr/bin/env bash
# Run in this checkout with the adjacent pinned math checkout.
set -euo pipefail
root="$(git rev-parse --show-toplevel)"
work="$root/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses"
cd "$root"
node graph/github_math.cjs "$work"/*.md
for test in options network; do
    python3 -B "$work/$test.py"
done
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
for unit in Budget Mixed Recover Cuts; do
    git show "33e9dac33a3c8a444db4a7df096662c8421acf18:programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/$unit.lean" > "$scratch/$unit.lean"
done
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
pinned="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
export LEAN_PATH="$pinned"
lean --version
for unit in Fibers Top Cover; do
    lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$unit.lean"
done
for unit in Budget Mixed Recover Cuts; do
    lean -t 0 -DwarningAsError=true -j 2 --root="$scratch" "$scratch/$unit.lean"
done
