#!/bin/sh
# From the repository root with the pinned parent commits available.
set -eu
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin
unset PYTHONOPTIMIZE
python3 -B "$ticket/coverage.py"
python3 -B "$ticket/copies.py"
python3 -B "$ticket/slabs.py"
git show 5bf8f43cb9dffb4d47a81bd7e34ef2726935e955:programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/slots.py |
    python3 -B -c 'import sys
source = sys.stdin.read()
assert source.strip()
exec(compile(source, "pinned-slots.py", "exec"))'
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for piece in Cover Copies
do
    "$HOME/.elan/bin/lean" --threads=1 "../$ticket/$piece.lean"
done
