#!/bin/sh
# Run from the repository root with a built project at the specified Mathlib.
set -eu
project=${1:-../math}
revision=c44e0c8ee63ca166450922a373c7409c5d26b00b
dir=$(cd "$(dirname "$0")" && pwd)
lake=${LAKE:-"$HOME/.elan/bin/lake"}
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = "$revision"
work=$(mktemp -d)
trap 'rm -f "$work/Witness.olean"; rmdir "$work"' EXIT
(
    cd "$project"
    "$lake" env lean --version
    "$lake" env lean --trust=0 -DwarningAsError=true --root="$dir" \
        -o "$work/Witness.olean" "$dir/Witness.lean"
    "$lake" env sh -c 'LEAN_PATH="$1:$LEAN_PATH" lean --trust=0 -DwarningAsError=true "$2"' \
        check "$work" "$dir/Cover.lean"
)
