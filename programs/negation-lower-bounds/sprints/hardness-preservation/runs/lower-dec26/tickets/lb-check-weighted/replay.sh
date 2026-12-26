#!/bin/sh
# Run from the repository root. All imported research proofs come from Git.
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
tickets=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets
pin=82255e09f501b98cb4c4dfdb3afc3d96d7fcb624
colors=66e5a839b37631e1df797e034d21fffae1f71cb0
git show "$colors:$tickets/lb-residual-thresholds/Colors.lean" > "$tmp/Colors.lean"
for unit in Ranks Join; do
    git show "$pin:$tickets/lb-residual-weighted/$unit.lean" > "$tmp/$unit.lean"
done
cp "$here/Adaptive.lean" "$here/Joint.lean" "$tmp/"
(
    export LEAN_PATH="$(python3 -c 'from pathlib import Path;print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
    cd lean
    export LEAN_PATH="$tmp:$LEAN_PATH"
    for unit in Colors Ranks Join Joint Adaptive; do
        "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --root="$tmp" \
            -o "$tmp/$unit.olean" "$tmp/$unit.lean"
    done
)
python3 -B "$here/stress.py"
