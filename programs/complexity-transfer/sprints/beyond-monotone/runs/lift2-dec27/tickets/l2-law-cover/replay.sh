#!/bin/sh
set -eu
ticket=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$ticket" rev-parse --show-toplevel)
python3 -B "$ticket/replay.py"
cd "$root/lean"
compiler="$HOME/.elan/bin/lean"
if [ ! -x "$compiler" ]; then compiler=lean; fi
"$compiler" --version
for f in Cover.lean Pair.lean; do
    "$compiler" --trust=0 -DwarningAsError=true "$ticket/$f"
done
cd "$root"
node graph/github_math.cjs "$ticket"/*.md
