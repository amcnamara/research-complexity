#!/bin/sh
# Run from the repository root with Mathlib built in the sibling math checkout.
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack
python3 -B "$ticket/energy.py"
python3 -B "$ticket/slack.py"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for name in Energy Band Round
do
    "$HOME/.elan/bin/lean" --threads=1 "../$ticket/$name.lean"
done
