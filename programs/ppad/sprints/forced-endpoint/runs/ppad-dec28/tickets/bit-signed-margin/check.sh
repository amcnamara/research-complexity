#!/bin/sh
# From the repository root with the sibling Mathlib checkout already built.
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin
python3 -B "$ticket/slots.py"
python3 -B "$ticket/margin.py"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for name in Slots Amplify
do
    "$HOME/.elan/bin/lean" --threads=1 "../$ticket/$name.lean"
done
