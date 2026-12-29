#!/usr/bin/env bash
set -euo pipefail
root="$(git rev-parse --show-toplevel)"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-validity-invariance"
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
cmp "$root/lean/lean-toolchain" lean-toolchain
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
paths="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep '^\./\./\.lake/packages/' | paste -sd ':' -)"
export LEAN_PATH="$paths"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Validity.lean"

lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Shift.lean"

lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Headers.lean"
