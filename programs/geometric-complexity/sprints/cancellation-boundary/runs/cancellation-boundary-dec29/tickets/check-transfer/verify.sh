#!/bin/sh
# Run from the root of this checkout with the adjacent math dependency.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
scratch=$(mktemp -d "$here/.proof.XXXXXXXX")
trap 'rm -f "$scratch/Buckets.lean" "$scratch/Buckets.olean" "$scratch/Certificates.olean"; rmdir "$scratch"' EXIT
pin=ba12fc3c5e637c344a42e707c530ef53d5877021
parent=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer
git show "$pin:$parent/Buckets.lean" > "$scratch/Buckets.lean"
cd lean
export LEAN_PATH="$scratch:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
verify() {
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$@"
}
verify --root="$scratch" -o "$scratch/Buckets.olean" "$scratch/Buckets.lean"
verify --root="$here" -o "$scratch/Certificates.olean" "$here/Certificates.lean"
verify --root="$here" "$here/Slacks.lean"
