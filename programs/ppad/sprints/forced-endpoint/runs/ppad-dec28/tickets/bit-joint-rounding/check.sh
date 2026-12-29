#!/bin/sh
# From the repository root, with Mathlib already built in the sibling math tree.
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-rounding
python3 -B "$ticket/pattern.py"
python3 -B "$ticket/joint.py"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for name in Pattern Labels Thin
do
    "$HOME/.elan/bin/lean" --threads=1 "../$ticket/$name.lean"
done
