#!/usr/bin/env bash
set -euo pipefail
ticket=$(cd "$(dirname "$0")" && pwd)
repo=$(git -C "$ticket" rev-parse --show-toplevel)
math=${MATH_PROJECT:-"$repo/../math"}
lean=${LEAN:-"$HOME/.elan/bin/lean"}
cd "$repo/lean"
export LEAN_PATH=""
for path in "$math"/.lake/packages/*/.lake/build/lib/lean; do
  if test -d "$path"; then LEAN_PATH="${LEAN_PATH:+$LEAN_PATH:}$path"; fi
done
if (( $# == 0 )); then set -- Coupling Blocks counts words; fi
"$lean" --version
for file in "$@"; do
  case "$file" in
    counts|words) python3 -B "$ticket/$file.py" ;;
    *) "$lean" --trust=0 -DwarningAsError=true --root="$ticket" "$ticket/$file.lean" ;;
  esac
done
