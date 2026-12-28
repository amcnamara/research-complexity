#!/bin/bash
# From the checkout root with the local Mathlib packages built.
set -euo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-placement
for program in pair named rare; do python3 -B "$here/$program.py"; done

# Read the comparison scripts from their exact published trees. Preserve the
# directory relation between stream.py and the CLOCK parser it checks.
python3 -B - <<'PY'
from pathlib import Path
from subprocess import check_output, run
from sys import executable
from tempfile import TemporaryDirectory

with TemporaryDirectory() as tmp:
    for directory, prefix, files in [
        ("mean", "d49ad9d0221f07e53aa8f09d2bb105d67c82a987:programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/", ["mean_vote.py"]),
        ("prior", "8470a4dc0a4550dfed4d1e6c201875eb7b4a9277:programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-order/", ["placement.py"]),
        ("l2-clock", "bab9e693be0929557b1865c31e2ba1d4125ccc46:programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/", ["controls.py"]),
        ("defect", "8f2db019633118424c4834f8e81ee9377820cde0:programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/", ["stream.py", "test_copies.py", "bands.py"]),
    ]:
        d = Path(tmp) / directory
        d.mkdir()
        for file in files:
            (d/file).write_bytes(check_output(["git", "show", prefix+file]))
            if file != "controls.py":
                run([executable, "-B", str(d/file)], check=True)
PY

(
    cd lean
    LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
    export LEAN_PATH
    check_lean() {
        "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin
    }
    git show '8470a4dc0a4550dfed4d1e6c201875eb7b4a9277:programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-order/Conditional.lean' | check_lean
    git show 'd49ad9d0221f07e53aa8f09d2bb105d67c82a987:programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/MeanVote.lean' | check_lean
    for name in Pair Place Limits; do check_lean < "../$here/$name.lean"; done
)
node graph/github_math.cjs "$here"/*.md
