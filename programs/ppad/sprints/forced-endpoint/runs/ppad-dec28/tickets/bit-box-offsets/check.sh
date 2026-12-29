#!/bin/sh
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets
python3 -B "$ticket/currents.py"
python3 -B "$ticket/tiles.py"
python3 -B "$ticket/packing.py"
node graph/github_math.cjs "$ticket/currents.md" "$ticket/tiles.md" "$ticket/print.md" "$ticket/result.md"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Counting Adaptive
do
    "$HOME/.elan/bin/lean" --threads=1 "../$ticket/$file.lean"
done
