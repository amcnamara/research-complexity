#!/bin/sh
# Run from the checkout root with the sibling mathlib build available.
set -eu
d=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d "$d/.lean.XXXXXXXX")
cleanup() {
  for module in Gates Threshold Orders Bounds; do
    rm -f "$tmp/$module.olean"
  done
  rmdir "$tmp"
}
trap cleanup EXIT
cd lean
export LEAN_PATH="$tmp:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for module in Gates Threshold Orders Bounds
do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$d" \
    -o "$tmp/$module.olean" "$d/$module.lean"
done
