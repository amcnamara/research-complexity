#!/bin/sh
# Run from the checkout root with a built Mathlib project.
set -eu
project=$(cd "$1" && pwd)
dir=$(cd "$(dirname "$0")" && pwd)
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
LEAN_PATH=$(printf '%s:' "$project"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH
cd lean
compiler="$HOME/.elan/bin/lean"
"$compiler" --version
for file in Boundary Exposure Slice
do
    "$compiler" --trust=0 -DwarningAsError=true "$dir/$file.lean"
done
