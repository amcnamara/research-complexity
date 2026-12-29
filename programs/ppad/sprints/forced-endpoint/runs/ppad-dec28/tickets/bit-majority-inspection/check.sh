#!/bin/sh
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-majority-inspection
python3 -B "$ticket/ports.py"
python3 -B "$ticket/template.py"
python3 -B "$ticket/cube.py"
node graph/github_math.cjs "$ticket/greedy.md" "$ticket/projection.md" "$ticket/result.md"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Greedy Cube
do
    "$HOME/.elan/bin/lean" --threads=1 "../$ticket/$file.lean"
done
