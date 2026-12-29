#!/bin/sh
# From the checkout root. The sibling math checkout must already be built.
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-any-vertices
(
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    for name in Pairs Route Turn Rows
    do
        "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$ticket/$name.lean"
    done
)
for name in pairs route turn rows
do
    python3 -B "$ticket/$name.py"
done
