#!/bin/sh
set -eu
ticket=$(cd "$(dirname "$0")" && pwd)
repo=$(git -C "$ticket" rev-parse --show-toplevel)
cd "$ticket"
python3 -B examples.py
python3 -B finite.py
python3 -B costs.py
python3 -B profiles.py
python3 -B routes.py
python3 -B retention.py
cd "$repo/lean"
compiler="$HOME/.elan/bin/lean"
if [ ! -x "$compiler" ]; then compiler=lean; fi
"$compiler" --version
for proof in Masks.lean Residues.lean Block.lean; do
    "$compiler" --trust=0 -DwarningAsError=true "$ticket/$proof"
done
cd "$repo"
node graph/github_math.cjs "$ticket"/*.md
