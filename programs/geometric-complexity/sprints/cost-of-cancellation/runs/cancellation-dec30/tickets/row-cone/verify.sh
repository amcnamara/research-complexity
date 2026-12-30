#!/bin/sh
# Run from the repository root with the pinned sibling mathlib build.
set -eu
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/row-cone
python3 -B "$d/box.py"
python3 -B "$d/control.py"
node graph/github_math.cjs "$d"/*.md
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cone.lean"
