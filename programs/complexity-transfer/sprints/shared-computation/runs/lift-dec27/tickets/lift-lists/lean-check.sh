#!/bin/sh
# Run with sh from the repository root. Keep the two local imports temporary.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d "$here/leancheck.XXXXXXXX")
trap 'rm -f "$work/Port.olean" "$work/Pair.olean"; rmdir "$work"' EXIT
cd lean
export LEAN_PATH="$work"
for name in Port Pair
do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$here" -o "$work/$name.olean" "$here/$name.lean"
done
"$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$here" "$here/Threshold.lean"
"$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$here" "$here/Recovery.lean"
