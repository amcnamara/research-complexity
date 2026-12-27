#!/bin/sh
# Replay the pinned zero-loss dependencies and the bounded-error extension.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
out=$(mktemp -d "$here/.replay.XXXXXXXX")
trap 'rm -f "$out/BatchError.lean" "$out/BatchError.olean" && rmdir "$out"' EXIT
pin=81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f
parent=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-error/BatchError.lean
git -C "$root" show "$pin:$parent" > "$out/BatchError.lean"
packages="$root/../math/.lake/packages"
export LEAN_PATH="$out:$(printf '%s:' "$packages"/*/.lake/build/lib/lean)"
cd "$root/lean"
lean="$HOME/.elan/bin/lean"
"$lean" --root="$out" --trust=0 -DwarningAsError=true \
  -o "$out/BatchError.olean" "$out/BatchError.lean"
"$lean" --trust=0 -DwarningAsError=true "$here/OneMiss.lean"
