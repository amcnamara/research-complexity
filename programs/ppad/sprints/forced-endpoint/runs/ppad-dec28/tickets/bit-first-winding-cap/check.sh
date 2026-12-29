#!/bin/sh
set -eu
ev=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
export PATH="$HOME/.elan/bin:$PATH"
cd "$(git -C "$ev" rev-parse --show-toplevel)/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
python3 -B - "$ev" <<'PY'
from pathlib import Path
import os, subprocess, sys, tempfile
ev = Path(sys.argv[1])
root = ev.parents[7]
base = 'programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/'
sources = [
    ('00a63139f0fc10ffa3b36468512807118cf7c0b0', 'bit-winding-cost/Digits.lean'),
    ('1ab55ae092d0b4caeb9e25a202a067f68f321ec9', 'bit-gap-intervals/Rounded.lean'),
    ('3db3894696e917ac8a36424295c1ebb2057256f4', 'bit-even-winding/Even.lean'),
    ('3db3894696e917ac8a36424295c1ebb2057256f4', 'bit-even-winding/Lower.lean'),
]
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    env = dict(os.environ, LEAN_PATH=tmp+":"+os.environ["LEAN_PATH"])
    flags = ["lean", "-t0", "-j", "1", "-DwarningAsError=true"]
    for rev, name in sources:
        data = subprocess.check_output(["git", "-C", root, "show", rev+":"+base+name])
        path = out/Path(name).name
        path.write_bytes(data)
        subprocess.run([*flags, "--root="+tmp, "-o", path.with_suffix(".olean"), path],
                       env=env, check=True)
    for name in ("Transition", "Extension", "Six", "Fixed"):
        subprocess.run([*flags, "--root="+str(ev), "-o",out/(name+".olean"),ev/(name+".lean")], env=env, check=True)
PY
