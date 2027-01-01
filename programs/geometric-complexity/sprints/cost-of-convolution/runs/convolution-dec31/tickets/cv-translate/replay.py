"""Run the Lean checks against the published rectangle proof and pinned toolchain."""

import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[7]
RECTANGLES = (
    "31e6f84c55f6f7cfd5fabf987014f16ff606865a:"
    "programs/geometric-complexity/sprints/cancellation-boundary/"
    "runs/cancellation-boundary-dec29/tickets/face-transfer/Buckets.lean"
)


def main():
    packages = REPO.parent / "math/.lake/packages"
    lean = [str(Path.home() / ".elan/bin/lean"), "-j2", "--trust=0", "-DwarningAsError=true"]
    with TemporaryDirectory(dir=HERE) as temp:
        parent = Path(temp) / "PortBuckets.lean"
        parent.write_bytes(subprocess.check_output(["git", "show", RECTANGLES], cwd=REPO))
        paths = [temp, *(str(p) for p in packages.glob("*/.lake/build/lib/lean"))]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))
        for args in (
            [f"--root={temp}", "-o", str(parent.with_suffix(".olean")), str(parent)],
            [f"--root={HERE}", "-o", str(Path(temp) / "ExitRows.olean"), str(HERE / "ExitRows.lean")],
            [str(HERE / "Weighted.lean")],
            [str(HERE / "Anchors.lean")],
            [str(HERE / "Faces.lean")],
            [str(HERE / "Local.lean")],
        ):
            subprocess.run(lean + args, cwd=REPO / "lean", env=env, check=True)


if __name__ == "__main__":
    main()
