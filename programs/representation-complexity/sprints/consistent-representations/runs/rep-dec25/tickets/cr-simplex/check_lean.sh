#!/bin/sh
# Run in a Lean 4.19.0 Mathlib environment with the path to this file.
set -eu
here=$(CDPATH='' cd "$(dirname "$0")" && pwd)
temp=$(mktemp -d)
trap 'rm -f "$temp/PairCut.lean" "$temp/PairCut.olean"; rmdir "$temp"' EXIT
cp "$here/../cr-pairing/PairCut.lean" "$temp/PairCut.lean"
lake env lean --trust=0 -DwarningAsError=true --root="$temp" \
    -o "$temp/PairCut.olean" "$temp/PairCut.lean"
LEAN_PATH="$temp${LEAN_PATH:+:$LEAN_PATH}" lake env lean --trust=0 \
    -DwarningAsError=true "$here/Simplex.lean"
