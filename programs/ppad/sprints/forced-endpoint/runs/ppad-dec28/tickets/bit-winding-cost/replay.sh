#!/bin/sh
# From the main checkout, with the sibling math build available.
set -eu
ev="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-winding-cost"
node graph/github_math.cjs "$ev/"*.md
python3 -B "$ev/digits.py"
python3 -B "$ev/moments.py"
python3 -B "$ev/cost.py"
(
    export PATH="$HOME/.elan/bin:$PATH"
    cd ../math
    test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
    test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
    export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
    lean --version
python3 -B - "$ev" <<'PY'
from pathlib import Path
import os, subprocess, sys, tempfile
source = Path(sys.argv[1])
with tempfile.TemporaryDirectory() as out:
    env = dict(os.environ, LEAN_PATH=out+":"+os.environ["LEAN_PATH"])
    for name in ("Digits", "Boundary", "Bands"):
        flags = ["-o", str(Path(out)/"Digits.olean")] if name == "Digits" else []
        subprocess.run(["lean", "-t0", "-j", "1", "-DwarningAsError=true",
                        "--root="+str(source), *flags, str(source/(name+".lean"))],
                       env=env, check=True)
PY
)
python3 -B - "$ev" <<'PY'
import os, pathlib, subprocess, sys, tempfile

base = 'programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/'
sources = [
    ('9c794f62e87c224f76a579eaafe4f90e56bc46b4', 'bit-seam-samples', ('gaps.py', 'compact.py', 'grid.py')),
    ('f21bc0bcdb19fe811e8040e6a709c96f6edc8edd', 'bit-gap-degree', ('placements.py',)),
]
with tempfile.TemporaryDirectory() as tmp:
    for revision, folder, names in sources:
        for name in names:
            code = subprocess.check_output(['git', 'show', f'{revision}:{base}{folder}/{name}'])
            (pathlib.Path(tmp)/name).write_bytes(code)
    subprocess.run([sys.executable, '-B', '-u', sys.argv[1]+'/geometry.py'],
                   check=True, env=dict(os.environ, PYTHONPATH=tmp))
PY
