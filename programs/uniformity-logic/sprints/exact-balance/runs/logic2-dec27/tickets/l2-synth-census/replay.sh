#!/bin/bash
# Run from the repository root with the pinned prebuilt Lake packages.
set -o pipefail
here=$(dirname "$0")
set -eu
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
leanChecked() { "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -j2 -DwarningAsError=true "$@"; }

# Run the imported motion and count inequalities, and their finite controls.
python3 -B - "$toolchain" <<'PY'
from pathlib import Path
import subprocess, sys, tempfile
tc = sys.argv[1]
path = 'programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/'
lean = Path.home()/'.elan/bin/lean'
inputs = [
    ('3b6ec94f00b16fc3c39725e16380c3006133f3b0', 'l2-decide-common', 'Motion', 'motion'),
    ('e3d8d2959628d43d981375fce23feaca89a7e561', 'l2-decide-batch', 'Count', 'toy_walk')
]
for rev, d, name, test in inputs:
    def get(f):
        return subprocess.check_output(['git','show',rev+':'+path+d+'/'+f])
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp)/(name+'.lean')
        src.write_bytes(get(name+'.lean'))
        subprocess.run([lean,'+'+tc,'-j2','--trust=0','-DwarningAsError=true',src],check=True)
    scope = {'__name__':'pinned_control'}
    exec(compile(get('controls.py'),d+'/controls.py','exec'),scope)
    scope[test]()
PY

for name in Bracket Charges Chain; do
    leanChecked "$here/$name.lean"
done
python3 -B - "$here" "$toolchain" <<'PY'
import os, subprocess, sys, tempfile
from pathlib import Path
here, tc = Path(sys.argv[1]), sys.argv[2]
batch = 'e3d8d2959628d43d981375fce23feaca89a7e561:programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/'
lean = Path.home()/'.elan/bin/lean'
with tempfile.TemporaryDirectory() as path:
    tmp = Path(path)
    env = dict(os.environ, LEAN_PATH=path+os.pathsep+os.environ['LEAN_PATH'])
    for name in ['Pools','Decode']:
        src = name+'.lean'
        data = ((here/src).read_bytes() if name=='Decode'
                else subprocess.check_output(['git','show',batch+src]))
        (tmp/src).write_bytes(data)
        subprocess.run([lean,'+'+tc,'-j2','--trust=0','-DwarningAsError=true',
                        '-o',name+'.olean',src],cwd=tmp,env=env,check=True)
PY

for name in bands codec charges limits; do
    python3 -B "$here/$name.py"
done
node graph/github_math.cjs "$here"/*.md
