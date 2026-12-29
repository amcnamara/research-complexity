#!/bin/sh
# From the repository root. Compile the pinned clock locally without changing it.
set -eu
base=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets
here=$base/bit-rounding-gap
pin=f9c7593b67faacd18dd9c38bc887abf8d06cfa9c
tmp=$(mktemp -d "$PWD/$here/.clock.XXXXXX")
trap 'rm -f "$tmp/Clock.lean" "$tmp/Clock.olean"; rmdir "$tmp"' EXIT
git show "$pin:$base/bit-free-completion/Clock.lean" >"$tmp/Clock.lean"

cd lean
export LEAN_PATH="$tmp:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
lean="$HOME/.elan/bin/lean"
"$lean" --threads=1 --root="$tmp" -o "$tmp/Clock.olean" "$tmp/Clock.lean"
"$lean" --threads=1 "../$here/Tagged.lean"
"$lean" --threads=1 "../$here/FaceMass.lean"
"$lean" --threads=1 "../$here/PairBudget.lean"
