#!/bin/sh
set -eu
# Run at the repository root. Compile pinned sources in a temporary directory.
(cd lean && python3 -B - <<'PY'
from pathlib import Path
import os, subprocess, tempfile
root = Path.cwd().parent
with tempfile.TemporaryDirectory() as temp:
    for name in ("Pivot", "Colors", "Thin", "Slots"):
        src = ("bd5d61b1c8e2339ef3d33c1a06221582cefdad72:programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full" if name == "Pivot"
               else "66e5a839b37631e1df797e034d21fffae1f71cb0:programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds")
        p = Path(temp) / (name + ".lean")
        p.write_bytes(subprocess.check_output(["git", "show", src + "/" + p.name], cwd=root))
        cmd = [str(Path.home() / ".elan/bin/lean"), "--trust=0", "-t0",
               "-DwarningAsError=true", "--root="+temp, "-o", str(p.with_suffix(".olean")), str(p)]
        subprocess.run(cmd, env=dict(os.environ, LEAN_PATH=temp), check=True)
PY
)
export LEAN_PATH="$(python3 -c 'from pathlib import Path;print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-subsets/Subsets.lean)
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-subsets/panels.py
