#!/usr/bin/env bash
# Run from this checkout with the adjacent pinned math checkout available.
set -euo pipefail
root="$(git rev-parse --show-toplevel)"
work="$root/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general"
prior="programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense"
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
git -C "$root" show "16e327aed102dd7ca5104148ef2ec255ffbd212e:$prior/Histogram.lean" > "$scratch/Histogram.lean"
git -C "$root" show "09807067f1e1b13162a8e6cf6a4b4dafbe930600:$prior/Loss.lean" > "$scratch/Loss.lean"
cd "$root"
for test in channels orient walks; do
  python3 -B "$work/$test.py"
done
node graph/github_math.cjs "$work"/*.md
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
pinned="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
export LEAN_PATH="$pinned"
lean --version
for unit in Count Orient Returns Stars; do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$unit.lean"
done
for unit in Histogram Loss; do
  lean -t 0 -DwarningAsError=true -j 2 --root="$scratch" "$scratch/$unit.lean"
done
