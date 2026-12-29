"""Compile the ticket's Lean sources in order, in a disposable module directory."""

import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "GOAL.md").is_file())
HOME = Path.home()
LIB = HOME / "Workspace/math/.lake/packages"


def check():
    with TemporaryDirectory() as build:
        paths = [build, *(str(p) for p in LIB.glob("*/.lake/build/lib/lean"))]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))
        reports = 0
        modules = ("Budget", "Capacity", "Layout", "Witness")
        later = ("Pack", "Local", "Product")
        for name in modules + tuple(n for n in later if (HERE/(n+".lean")).exists()):
            args = [HOME/".elan/bin/lean", "-j2", "--trust=0",
                    "-DwarningAsError=true", "-R", HERE, "-o",
                    Path(build)/(name+".olean"), HERE/(name+".lean")]
            p = subprocess.run(args, cwd=ROOT/"lean", env=env, text=True,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            print(p.stdout, end="", flush=True)
            p.check_returncode()
            assert "sorryAx" not in p.stdout
            reports += sum(line.startswith("'") and "axiom" in line
                           for line in p.stdout.splitlines())
        print(reports, "axiom reports")


if __name__ == "__main__":
    check()
