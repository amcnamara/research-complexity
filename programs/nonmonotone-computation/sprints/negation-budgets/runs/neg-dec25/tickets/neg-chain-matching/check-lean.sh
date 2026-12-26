#!/bin/sh
set -eu

# Run from the repository root. Import the previously checked parity lemma
# from an immutable source file without writing build products to the tree.
ticket=$(cd "$(dirname "$0")" && pwd)
tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT
base=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets
git show "74036c8437a524ba69a0c909c61bf316a9653d47:$base/neg-chain-shift/Petals.lean" > "$tmpdir/Petals.lean"
cd lean
lean --version
lean --root="$tmpdir" -o "$tmpdir/Petals.olean" "$tmpdir/Petals.lean"
LEAN_PATH="$tmpdir" lean "$ticket/Paths.lean"
