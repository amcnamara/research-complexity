#!/bin/sh
# Run from the repository root with built Mathlib in the sibling math checkout.
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-grid
python3 -B "$ticket/slices.py"
python3 -B "$ticket/blocks.py"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for name in Quadratic Difference Incidence Projection
do
    "$HOME/.elan/bin/lean" --threads=1 "../$ticket/$name.lean"
done
