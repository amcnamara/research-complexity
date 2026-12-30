#!/bin/sh
# Run from the root of this checkout with the adjacent math dependency.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
scratch=$(mktemp -d "$here/.proof.XXXXXXXX")
trap 'rm -f "$scratch/Parity.olean"; rmdir "$scratch"' EXIT
cd lean
export LEAN_PATH="$scratch:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
verify() {
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$@"
}
verify --root="$here" -o "$scratch/Parity.olean" "$here/Parity.lean"
verify --root="$here" "$here/Witness.lean"
verify --root="$here" "$here/Faces.lean"
