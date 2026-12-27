#!/usr/bin/env bash
# Run in the research checkout, with the adjacent pinned math checkout.
set -euo pipefail
root="$(git rev-parse --show-toplevel)"
work="$root/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary"
cd "$root"
node graph/github_math.cjs "$work"/*.md
for test in stress examples layout; do
    python3 -B "$work/$test.py"
done
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
pinned="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
export LEAN_PATH="$pinned"
lean --version
for unit in Budget Mixed Recover Cuts; do
    lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$unit.lean"
done
