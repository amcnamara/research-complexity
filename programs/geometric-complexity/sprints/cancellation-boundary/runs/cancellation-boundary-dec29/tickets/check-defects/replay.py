"""Run from the checkout root. Read the parent tests at the exact review pin."""

import os
from pathlib import Path
import subprocess
import sys


PIN = "f7446a038483b1a4890f45354b97ecf59c1e0b1e"


def main():
    root = Path.cwd()
    here = Path(__file__).resolve().parent
    parent = here.relative_to(root).parent / "small-defect"
    libs = sorted((root.parent / "math/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, libs)))
    lean = [Path.home() / ".elan/bin/lean", "-j2", "--trust=0",
            "-DwarningAsError=true", "--stdin"]

    def run(name, data):
        print(name, flush=True)
        if name.endswith(".lean"):
            subprocess.run(lean, cwd=root / "lean", env=env, input=data, check=True)
        else:
            subprocess.run([sys.executable, "-B", "-"], input=data, check=True)

    for name in ("chord.py", "sparsetest.py", "tables.py", "Chord.lean", "Defect.lean"):
        run(name, subprocess.check_output(["git", "show", f"{PIN}:{parent / name}"]))
    for name in ("Ties.lean", "Grid.lean", "Cuts.lean", "stress.py"):
        run(name, (here / name).read_bytes())


if __name__ == "__main__":
    main()
