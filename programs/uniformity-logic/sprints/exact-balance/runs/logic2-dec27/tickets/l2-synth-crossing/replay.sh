#!/bin/bash
# Run from the checkout root with the prebuilt Lake packages.
set -o pipefail
here=$(dirname "$0")
set -eu
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
leanChecked() { "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$@"; }

prev=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-traces
pin=b1885c6b0eb4dd1769ac086ed0ee4090ce35f2ab
for name in replay.sh checks.md entropy.md separation.md Traces.lean Omissions.lean Gate.lean entropy.py separation.py; do
    git show "$pin:$prev/$name" | cmp - "$prev/$name"
done
bash "$prev/replay.sh"

for name in Strides Crossing Tilt Support; do
    leanChecked "$here/$name.lean"
done
python3 -B - "$here" "$toolchain" <<'PY'
import os, subprocess, sys, tempfile
from pathlib import Path
here, tc = Path(sys.argv[1]), sys.argv[2]
pin = '69ae7622a47c0fd22e3cd7c13768db5643584959'
span = 'programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-span'
union = 'programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-union'
lean = Path.home()/'.elan/bin/lean'
with tempfile.TemporaryDirectory() as blank:
    tmp = Path(blank)
    env = dict(os.environ, LEAN_PATH=blank+os.pathsep+os.environ['LEAN_PATH'])
    for name in ['Grid','Flats','Mixtures','Overlap','Cost']:
        src = name+'.lean'
        if name == 'Cost':
            data = (here/src).read_bytes()
        else:
            folder = union if name == 'Overlap' else span
            data = subprocess.check_output(['git','show',pin+':'+folder+'/'+src])
        (tmp/src).write_bytes(data)
        subprocess.run([lean,'+'+tc,'-j2','--trust=0','-DwarningAsError=true',
                        '-o',name+'.olean',src], cwd=tmp,env=env,check=True)
PY

for name in shared cost projections scan; do
    python3 -B "$here/$name.py"
done
node graph/github_math.cjs "$here"/*.md
