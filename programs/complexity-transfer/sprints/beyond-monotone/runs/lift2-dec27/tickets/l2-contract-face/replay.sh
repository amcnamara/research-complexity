#!/bin/sh
set -eu
ticket=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$ticket" rev-parse --show-toplevel)
python3 -B "$ticket/face.py"
cd "$root/lean"
compiler="$HOME/.elan/bin/lean"
if [ ! -x "$compiler" ]; then compiler=lean; fi
"$compiler" --version
"$compiler" --trust=0 -DwarningAsError=true "$ticket/Face.lean"
cd "$root"
node graph/github_math.cjs "$ticket"/*.md
