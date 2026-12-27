#!/usr/bin/env bash
# Requires this checkout with history and the adjacent pinned math checkout.
set -euo pipefail
root="$(git rev-parse --show-toplevel)"
tickets=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets
work="$root/$tickets/l2-advice"
parent=63d72835f4414a1528bf90b77f67fbfd2f99a049
normal=a1f8ffffb39c219217461393fa358a6fa8e3879a
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
git -C "$root" show "$normal:$tickets/l2-difference/Local.lean" > "$scratch/Local.lean"
for unit in Classes Trace; do
  git -C "$root" show "$parent:$tickets/l2-four-way/$unit.lean" > "$scratch/$unit.lean"
done
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
pinned="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
export LEAN_PATH="$pinned"
lean --version
for unit in Mixture Completion; do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$unit.lean"
done
for unit in Local Classes Trace; do
  lean -t 0 -DwarningAsError=true -j 2 --root="$scratch" "$scratch/$unit.lean"
done
