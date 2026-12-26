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
pin=e5261a4265701768630c0cb4427c7cf1a926e530
git show "$pin:$base/Parity.lean" > "$out/Parity.lean"
for module in Pointers Agreement; do
    git show "$pin:$base-pointers/$module.lean" > "$out/$module.lean"
done
for module in Moments Decode; do
    git show "$pin:$base-decoding/$module.lean" > "$out/$module.lean"
done
for module in Weight Transfer AffineRows ExtraGraph; do
    git show "$pin:$base-extra/$module.lean" > "$out/$module.lean"
done
for module in Hull Counting Causal Endpoint; do
    git show "$pin:$base-groups/$module.lean" > "$out/$module.lean"
done
libs=$(find "$(dirname "$mathlib")" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)
export LEAN_PATH="$out:$libs"
cd lean
checker=${LEAN_BIN:-"$HOME/.elan/bin/lean"}
"$checker" --version
for module in Parity Pointers Agreement Moments Decode Weight Transfer AffineRows ExtraGraph Hull Counting Causal Endpoint \
    Restricted Differences Interleaved Amortized Proposals Joint Comparison; do
    src="$out"
    case "$module" in Restricted|Differences|Interleaved|Amortized|Proposals|Joint|Comparison) src="$here" ;; esac
    "$checker" --root="$src" --trust=0 -DwarningAsError=true \
        -o "$out/$module.olean" "$src/$module.lean"
done
