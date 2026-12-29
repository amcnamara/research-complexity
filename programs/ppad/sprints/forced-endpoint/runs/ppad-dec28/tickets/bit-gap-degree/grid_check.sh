#!/bin/sh
# From the main checkout, with the sibling math build available.
set -eu
ev="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree"
node graph/github_math.cjs "$ev/"*.md
python3 -B - "$ev" <<'PY'
import os, pathlib, subprocess, sys, tempfile

src = 'programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples'
revision = '9c794f62e87c224f76a579eaafe4f90e56bc46b4'
with tempfile.TemporaryDirectory() as tmp:
    for name in ('gaps.py', 'compact.py', 'grid.py'):
        contents = subprocess.check_output(['git', 'show', f'{revision}:{src}/{name}'])
        (pathlib.Path(tmp)/name).write_bytes(contents)
    subprocess.run([sys.executable, '-B', '-u', sys.argv[1]+'/placements.py'],
                   check=True, env=dict(os.environ, PYTHONPATH=tmp))
PY
