#!/bin/sh
# From the repository root, run sh path/to/verify.sh [--parent].
set -eu
here=$(dirname "$0")
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
case "${1:-}" in
    --parent)
        # Never run an unpinned copy. The parent's shell script expects a
        # path relative to the repository root and reads two older commits.
        python3 -B - "$here" <<'PY'
from hashlib import sha256
import json
import os
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory

here = Path(sys.argv[1])
base = here.parent.parent
revision = "fb7506716470346b3eabb04be95372e234b14757"
result = base/"results"/"sb-check-root.json"
record = json.loads(result.read_text())["review"]["pin"] if result.exists() else None
if record:
    assert record["revision"] == revision
folder = "programs/structural-barriers/sprints/necessary-information/runs/sb-dec27"
parent = folder+"/tickets/sb-root-noise"
paths = check_output(["git", "ls-tree", "-r", "--name-only", revision, "--", parent],
                     text=True).splitlines()
paths.append(folder+"/results/sb-root-noise.json")
assert len(paths) == 11
if record:
    assert set(paths) == set(record["files"])
with TemporaryDirectory(prefix="root-check-") as temp:
    d = Path(os.path.relpath(temp))
    for path in paths:
        data = check_output(["git", "show", revision+":"+path])
        if record:
            assert sha256(data).hexdigest() == record["files"][path]
        (d/Path(path).name).write_bytes(data)
    run([sys.executable, "-B", d/"replay.py"], check=True)
    run(["node", "graph/github_math.cjs", *sorted(d.glob("*.md"))], check=True)
    run(["sh", d/"verify.sh"], check=True)
PY
        ;;
    "") ;;
    *) echo "expected no argument or --parent" >&2; exit 2 ;;
esac
for unit in FirstFailure Selection
do
    "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/$unit.lean"
done
python3 -B "$here/grid.py"
python3 -B "$here/probability.py"
node graph/github_math.cjs "$here"/*.md
