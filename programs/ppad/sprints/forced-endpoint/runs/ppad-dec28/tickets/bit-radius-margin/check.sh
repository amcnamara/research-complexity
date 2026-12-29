#!/bin/sh
# Repository root, with the pinned parent commits and built sibling Mathlib.
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-radius-margin
python3 -B "$ticket/band.py"
python3 -B "$ticket/prefix.py"
node graph/github_math.cjs "$ticket/band.md" "$ticket/queries.md" "$ticket/result.md"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Band Pointer
do
    "$HOME/.elan/bin/lean" --threads=1 "../$ticket/$file.lean"
done
