#!/bin/sh
set -eu
ev=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
cd "$(git -C "$ev" rev-parse --show-toplevel)"
node graph/github_math.cjs "$ev/"*.md
python3 -B "$ev/expand.py"
python3 -B "$ev/checks.py"
sh "$ev/check.sh"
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
