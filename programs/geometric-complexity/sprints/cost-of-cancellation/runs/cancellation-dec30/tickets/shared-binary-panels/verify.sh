#!/bin/sh
# Run from the repository root with the pinned sibling mathlib build.
set -eu
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/shared-binary-panels
for f in panels guards blocks display roles paths
do
    python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Shared.lean"
