#!/bin/sh
# Use the pinned toolchain and sibling Mathlib packages.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
packages="$root/../math/.lake/packages"
export LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)"
cd "$root/lean"
"$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$here/InverseBatches.lean"
