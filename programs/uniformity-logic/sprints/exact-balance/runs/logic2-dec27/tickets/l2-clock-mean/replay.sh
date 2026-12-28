#!/bin/sh
# From any directory in this checkout, with the pinned lean/ toolchain.
set -eu
cd "$(git rev-parse --show-toplevel)"
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mean
for name in mean crossing containment waiters; do
    python3 -B "$D/$name.py"
done
(
    cd lean
    libs="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
    export LEAN_PATH="$libs"
    for name in Cells Crossing Containment; do
        "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true "../$D/$name.lean"
    done
)
node graph/github_math.cjs "$D"/*.md
