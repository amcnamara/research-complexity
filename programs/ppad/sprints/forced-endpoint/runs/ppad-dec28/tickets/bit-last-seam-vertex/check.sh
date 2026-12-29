#!/bin/sh
# Run from the repository root with the sibling math checkout already built.
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-last-seam-vertex
(
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    for name in Cone Bridge Collar Gap Tilt Winding Overlap Anchor Middle Fans Ranked Split Pace Batch Exact Corners Pins Frame
    do
        echo "$name.lean"
        "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$ticket/$name.lean"
    done
)
for name in cone bridge collar gap tilt rings overlap anchor middle fans ranked split pace batch exact corners pins frame
do
    echo "$name.py"
    python3 -B "$ticket/$name.py"
done
