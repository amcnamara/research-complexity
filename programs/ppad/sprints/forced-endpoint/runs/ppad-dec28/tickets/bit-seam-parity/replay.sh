#!/bin/sh
# From the main checkout, with the sibling math build available.
set -eu
ev="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-parity"
node graph/github_math.cjs "$ev/"*.md
python3 -B "$ev/rectangle.py"
python3 -B "$ev/lift_check.py"
(
    export PATH="$HOME/.elan/bin:$PATH"
    cd ../math
    test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
    test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
    export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
    lean --version
    for file in Cells Lift
    do
        lean -t0 -j 1 -DwarningAsError=true --root="$ev" "$ev/$file.lean"
    done
)
src=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples
scratch=$(mktemp -d)
cleanup_seam_replay() {
    rm -f "$scratch/gaps.py" "$scratch/compact.py" "$scratch/grid.py"
    rmdir "$scratch"
}
trap cleanup_seam_replay EXIT
for file in gaps compact grid
do
    git show 9c794f62e87c224f76a579eaafe4f90e56bc46b4:"$src/$file.py" > "$scratch/$file.py"
done
PYTHONPATH="$scratch" python3 -B -u "$ev/seam_check.py"
