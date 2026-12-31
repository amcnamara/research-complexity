#!/bin/sh
# Run from the checkout root.
set -eu
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-symmetry
python3 -B "$d/checks.py"
python3 -B "$d/aliases.py"
node graph/github_math.cjs "$d"/*.md
(
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    for f in Orbit Load; do
        "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
    done
)
