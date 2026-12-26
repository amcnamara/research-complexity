#!/bin/sh
# Run from the repository root. Use the published gate model unchanged.
set -eu
tickets=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets
dir=$tickets/sim-band-local
work=$(mktemp -d)
trap 'rm -f "$work/Interval.lean" "$work/Interval.olean"; rmdir "$work"' EXIT
git show 3d7a447baf23e513efaeadef4132cf9cdee1e655:$tickets/sim-check-intervals/Interval.lean > "$work/Interval.lean"
(
    cd lean
    compiler="${LEAN:-$HOME/.elan/bin/lean}"
    "$compiler" --version
    "$compiler" --trust=0 -DwarningAsError=true "../$dir/Windows.lean"
    "$compiler" --trust=0 -DwarningAsError=true --root="$work" \
        -o "$work/Interval.olean" "$work/Interval.lean"
    LEAN_PATH="$work" "$compiler" --trust=0 -DwarningAsError=true "../$dir/Glue.lean"
)
