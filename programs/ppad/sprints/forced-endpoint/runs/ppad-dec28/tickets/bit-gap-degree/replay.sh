#!/bin/sh
# From the main checkout, with the sibling math build available.
set -eu
ev="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree"
node graph/github_math.cjs "$ev/"*.md
python3 -B "$ev/real_check.py"
python3 -B "$ev/binary_check.py"
python3 -B "$ev/slices.py"
python3 -B "$ev/ranks.py"
(
    export PATH="$HOME/.elan/bin:$PATH"
    cd ../math
    test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
    test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
    export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
    lean --version
    for file in Fixed Parity
    do
        lean -t0 -j 1 -DwarningAsError=true --root="$ev" "$ev/$file.lean"
    done
)
sh "$ev/grid_check.sh"
