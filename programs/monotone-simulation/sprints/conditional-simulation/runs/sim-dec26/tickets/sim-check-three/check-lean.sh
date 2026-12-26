#!/bin/sh
# Run from the checkout root. Only Std and these two pinned files are used.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d -t check-three)
trap 'rm -f "$tmp"/Window.lean "$tmp"/Read.lean "$tmp"/Window.olean "$tmp"/Read.olean; rmdir "$tmp"' EXIT
rev=c7e5bc0afdeb9d3d3c1be19afff2b47bf37bc6b7
base=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets
git show "$rev:$base/sim-check-faces/Window.lean" > "$tmp/Window.lean"
git show "$rev:$base/sim-check-runs/Read.lean" > "$tmp/Read.lean"
cd lean
compiler="$HOME/.elan/bin/lean"
"$compiler" --version
export LEAN_PATH="$tmp"
for name in Window Read
do
    "$compiler" --trust=0 -DwarningAsError=true --root="$tmp" -o "$tmp/$name.olean" "$tmp/$name.lean"
done
for name in Split Compare
do
    "$compiler" --trust=0 -DwarningAsError=true "$dir/$name.lean"
done
