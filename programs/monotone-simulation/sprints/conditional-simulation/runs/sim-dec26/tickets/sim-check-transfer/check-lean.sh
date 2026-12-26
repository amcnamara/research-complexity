#!/bin/sh
# Run from the repository root. Compile the reviewed decoder in isolation.
set -eu
base=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets
revision=3d7a447baf23e513efaeadef4132cf9cdee1e655
scratch=$(mktemp -d)
trap 'rm -f "$scratch/Interval.lean" "$scratch/Interval.olean"; rmdir "$scratch"' EXIT
git show "$revision:$base/sim-check-intervals/Interval.lean" > "$scratch/Interval.lean"
(
    cd lean
    compiler="${LEAN:-$HOME/.elan/bin/lean}"
    "$compiler" --version
    "$compiler" --root="$scratch" -o "$scratch/Interval.olean" "$scratch/Interval.lean"
    LEAN_PATH="$scratch" "$compiler" "../$base/sim-check-transfer/Transfer.lean"
)
