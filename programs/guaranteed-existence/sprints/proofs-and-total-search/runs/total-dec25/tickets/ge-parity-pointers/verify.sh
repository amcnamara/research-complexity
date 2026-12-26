#!/usr/bin/env bash
# From the repository root. Set MATHLIB to the built v4.19.0 mathlib checkout.
set -euo pipefail
: "${MATHLIB:?Set MATHLIB to the built mathlib directory}"
mathlib=$(cd "$MATHLIB" && pwd)
test "$(git -C "$mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
here=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
source_path=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity/Parity.lean
git show "33aba738ae8456e3ed9201c0da2484d273d98b7f:$source_path" > "$out/Parity.lean"
libs=$(find "$(dirname "$mathlib")" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)
export LEAN_PATH="$out:$libs"
cd lean
checker=${LEAN_BIN:-"$HOME/.elan/bin/lean"}
"$checker" --version
for module in Parity Pointers Agreement Zero Split; do
    src="$here"
    if [[ "$module" == Parity ]]; then src="$out"; fi
    "$checker" --root="$src" --trust=0 -DwarningAsError=true \
        -o "$out/$module.olean" "$src/$module.lean"
done
