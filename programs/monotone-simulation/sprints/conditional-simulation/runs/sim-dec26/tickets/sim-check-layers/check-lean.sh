#!/bin/sh
# Run from the repository root with the pinned lean/lean-toolchain.
set -eu
tickets=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets
rev=3d7a447baf23e513efaeadef4132cf9cdee1e655
work=$(mktemp -d)
trap 'rm -f "$work/Interval.lean" "$work/Interval.olean"; rmdir "$work"' EXIT
git show "$rev:$tickets/sim-check-intervals/Interval.lean" > "$work/Interval.lean"
(
    cd lean
    compiler="${LEAN:-$HOME/.elan/bin/lean}"
    "$compiler" --version
    "$compiler" --trust=0 -DwarningAsError=true --root="$work" \
        -o "$work/Interval.olean" "$work/Interval.lean"
    "$compiler" --trust=0 -DwarningAsError=true "../$tickets/sim-check-layers/Records.lean"
    LEAN_PATH="$work" "$compiler" --trust=0 -DwarningAsError=true \
        "../$tickets/sim-check-layers/Substitute.lean"
)
