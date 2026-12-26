#!/bin/sh
set -eu
# Run from the checkout root. Build the pinned lemmas in a fresh directory.
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git show 934548d010ba43b48457859966305c9cad52d0c5:programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-lift/Loss.lean > "$tmp/Loss.lean"
cp "$here/Counting.lean" "$here/Sites.lean" "$tmp/"
(
    export LEAN_PATH="$(python3 -c 'from pathlib import Path;print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
    cd lean
    export LEAN_PATH="$tmp:$LEAN_PATH"
    for unit in Loss Counting Sites; do
        "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --root="$tmp" \
            -o "$tmp/$unit.olean" "$tmp/$unit.lean"
    done
)
python3 -B "$here/stress.py"
