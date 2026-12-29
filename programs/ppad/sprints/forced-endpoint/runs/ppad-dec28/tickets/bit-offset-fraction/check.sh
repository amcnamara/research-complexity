#!/bin/sh
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction
python3 -B "$ticket/storage.py"
python3 -B "$ticket/indices.py"
python3 -B "$ticket/routes.py"
python3 -B "$ticket/exposure.py"
node graph/github_math.cjs "$ticket/storage.md" "$ticket/layout.md" "$ticket/observations.md" "$ticket/result.md"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Coordinates Progress
do
    "$HOME/.elan/bin/lean" --threads=1 "../$ticket/$file.lean"
done
