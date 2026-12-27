#!/usr/bin/env bash
# Requires the repository's Lean toolchain and built mathlib.
set -euo pipefail
ticket=$(cd "$(dirname "$0")" && pwd)
repo=$(git -C "$ticket" rev-parse --show-toplevel)
math=${MATH_PROJECT:-"$repo/../math"}
lean=${LEAN:-"$HOME/.elan/bin/lean"}
build=$(mktemp -d "$ticket/.verify.XXXXXXXX")
trap 'find "$build" -type f -name "*.olean" -delete; rmdir "$build"' EXIT
cd "$repo/lean"
export LEAN_PATH="$build"
for path in "$math"/.lake/packages/*/.lake/build/lib/lean; do
  if test -d "$path"; then LEAN_PATH="$LEAN_PATH:$path"; fi
done
"$lean" --version
if (( $# == 0 )); then
  set -- Kernel Scores replay overlap costs guards
fi
for file in "$@"; do
  if [[ "$file" == replay || "$file" == overlap || "$file" == costs || "$file" == guards ]]; then
    python3 -B "$ticket/$file.py"
  else
    src="$ticket"
    "$lean" --trust=0 -DwarningAsError=true --root="$src" \
      -o "$build/$file.olean" "$src/$file.lean"
  fi
done
