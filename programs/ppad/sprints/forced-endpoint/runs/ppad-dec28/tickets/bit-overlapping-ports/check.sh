#!/bin/sh
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-ports
for test in inspection geometry printed budget
do
    python3 -B "$ticket/$test.py"
done
node graph/github_math.cjs "$ticket/inspection.md" "$ticket/layout.md" "$ticket/lists.md" "$ticket/result.md"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Inspection Lists
do
    "$HOME/.elan/bin/lean" --threads=1 "../$ticket/$file.lean"
done
