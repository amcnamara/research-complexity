#!/usr/bin/env bash
# Run from any directory with the repository's Lean toolchain and built mathlib.
set -euo pipefail
ticket=$(cd "$(dirname "$0")" && pwd)
repo=$(git -C "$ticket" rev-parse --show-toplevel)
math=${MATH_PROJECT:-"$repo/../math"}
lean=${LEAN:-"$HOME/.elan/bin/lean"}
build=$(mktemp -d "$ticket/.verify.XXXXXXXX")
trap 'rm "$build"/*.olean; rmdir "$build"' EXIT

cd "$repo/lean"
"$lean" --version
export LEAN_PATH="$build"
for path in "$math"/.lake/packages/*/.lake/build/lib/lean; do
  if test -d "$path"; then
    LEAN_PATH="$LEAN_PATH:$path"
  fi
done
for file in Charge Line Unrestricted Optimal Scopes; do
  "$lean" --trust=0 -DwarningAsError=true --root="$ticket" \
    -o "$build/$file.olean" "$ticket/$file.lean"
done
python3 -B "$ticket/replay.py"
python3 -B "$ticket/fibers.py"
