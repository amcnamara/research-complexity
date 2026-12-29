#!/bin/sh
# From the repository root with built Mathlib in the sibling math checkout.
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples
(
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    for name in Gaps Compact Strip
    do
        "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$ticket/$name.lean"
    done
)
for name in gaps compact grid staircase
do
    python3 -B "$ticket/$name.py"
done
