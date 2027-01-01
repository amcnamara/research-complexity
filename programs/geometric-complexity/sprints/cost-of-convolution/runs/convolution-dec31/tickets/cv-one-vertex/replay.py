"""Recheck the cone calculation with the published order inversion."""

import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[7]
PARENT = (
    "00eb0698031175440f45d71683aa99e186926eb5:"
    "programs/geometric-complexity/sprints/cost-of-convolution/"
    "runs/convolution-dec31/tickets/cv-translate/Faces.lean"
)


def main():
    packages = REPO.parent / "math/.lake/packages"
    lean = [str(Path.home() / ".elan/bin/lean"), "-j2", "--trust=0", "-DwarningAsError=true"]
    with TemporaryDirectory() as temp:
        parent = Path(temp) / "Faces.lean"
        parent.write_bytes(subprocess.check_output(["git", "show", PARENT], cwd=REPO))
        paths = [temp, *(str(p) for p in packages.glob("*/.lake/build/lib/lean"))]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))
        for args in (
            [f"--root={temp}", "-o", str(parent.with_suffix(".olean")), str(parent)],
            [str(HERE / "Cone.lean")],
            [str(HERE / "Star.lean")],
            [str(HERE / "Incidence.lean")],
            [str(HERE / "Tuples.lean")],
        ):
            subprocess.run(lean + args, cwd=REPO / "lean", env=env, check=True)


if __name__ == "__main__":
    main()
