#!/usr/bin/env bash
# From the repository root. Set MATHLIB to the built v4.19.0 mathlib checkout.
set -euo pipefail
: "${MATHLIB:?Set MATHLIB to the built mathlib directory}"
mathlib=$(cd "$MATHLIB" && pwd)
test "$(git -C "$mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
here=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
base=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity
pin=2d5303e13f3f5bf29178b7eef907edaa4f6b185e
git show "$pin:$base/Parity.lean" > "$out/Parity.lean"
for module in Pointers Agreement Zero Split; do
    git show "$pin:$base-pointers/$module.lean" > "$out/$module.lean"
done
libs=$(find "$(dirname "$mathlib")" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)
export LEAN_PATH="$out:$libs"
cd lean
checker=${LEAN_BIN:-"$HOME/.elan/bin/lean"}
"$checker" --version
for module in Parity Pointers Agreement Zero Split Moments Decode Segments Nearby FreePointers; do
    src="$out"
    case "$module" in Moments|Decode|Segments|Nearby|FreePointers) src="$here" ;; esac
    "$checker" --root="$src" --trust=0 -DwarningAsError=true \
        -o "$out/$module.olean" "$src/$module.lean"
done
