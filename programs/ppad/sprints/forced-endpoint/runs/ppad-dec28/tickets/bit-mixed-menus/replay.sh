#!/usr/bin/env bash
set -euo pipefail
root="$(git rev-parse --show-toplevel)"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-mixed-menus"
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
cmp "$root/lean/lean-toolchain" lean-toolchain
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
paths="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep '^\./\./\.lake/packages/' | paste -sd ':' -)"
export LEAN_PATH="$paths"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Toggle.lean"

lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Pins.lean"

cd "$root"
layout="programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-merged-terms"
flats="programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms"
git show "77d71c52ed51a82868366351b5d57d7dd562aa7a:$layout/checks.py" | cmp - "$layout/checks.py"
git show "ae966ef7e9271dda927056d610b1e4696ee31d4c:$flats/flats.py" | cmp - "$flats/flats.py"
PYTHONPATH="$root/$layout" python3 -B "$work/audit.py"
PYTHONPATH="$root/$flats" python3 -B "$work/split_check.py"
