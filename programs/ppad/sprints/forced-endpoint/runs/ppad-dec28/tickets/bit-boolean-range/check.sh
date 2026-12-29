#!/bin/sh
# Run from the repository root with the sibling math dependencies built.
set -eu
ticket="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-range"
scratch=$(mktemp -d)
trap 'rm -f "$scratch/Continuation.olean" "$scratch/Squares.olean"; rmdir "$scratch"' EXIT
export LEAN_PATH="$scratch:$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(
    cd lean
    lean_bin="$HOME/.elan/bin/lean"
    for name in Continuation Squares
    do
        "$lean_bin" --trust=0 -DwarningAsError=true --root="$ticket" \
            -o "$scratch/$name.olean" "$ticket/$name.lean"
    done
    for name in Degree Slots Rigidity Dyadic
    do
        "$lean_bin" --trust=0 -DwarningAsError=true --root="$ticket" "$ticket/$name.lean"
    done
)
for name in grid test_colours test_negative test_reservoirs test_separation
do
    python3 -B "$ticket/$name.py"
done
