#!/usr/bin/env bash
# Run from the repository root with a built Mathlib for Lean 4.19.0.
set -euo pipefail
: "${MATHLIB:?Set MATHLIB to the built mathlib directory}"
mathlib=$(cd "$MATHLIB" && pwd)
test "$(git -C "$mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
here=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
libs=$(find "$(dirname "$mathlib")" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)
export LEAN_PATH="$out:$libs"
cd lean
checker=${LEAN_BIN:-"$HOME/.elan/bin/lean"}
"$checker" --version
for module in Uniform RankTest Fibers Overlap Spectrum Threshold Puncture Independent Tuples Rare Walsh Spaces Certificate Logs Mutual Model Adaptive Defect; do
    "$checker" --root="$here" --trust=0 -DwarningAsError=true \
        -o "$out/$module.olean" "$here/$module.lean"
done
