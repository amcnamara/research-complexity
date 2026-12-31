#!/bin/sh
# Run from the repository root with the pinned Lean and sibling Mathlib build.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
python3 -B "$dir/test_signs.py"
python3 -B "$dir/test_grid.py"
node graph/github_math.cjs "$dir"/*.md
cd lean
build=$(mktemp -d "$dir/.formal.XXXXXXXX")
files='Layers Characters Tags Density Recovery Dictionary Minor AllSigns'
cleanup_build() {
    for module in $files
    do
        output="$build/$module.olean"
        if test -f "$output"
        then
            unlink "$output"
        fi
    done
    rmdir "$build"
}
trap cleanup_build EXIT
LEAN_PATH="$build:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
export LEAN_PATH
"$HOME/.elan/bin/lean" --version
for file in $files
do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true -R "$dir" \
        -o "$build/$file.olean" "$dir/$file.lean"
done
