"""Compile the matching dependencies and the masked refinement in order, in a disposable module directory."""

import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PREV = HERE.parent / "l3-prescribed-loss"
ROOT = next(p for p in HERE.parents if (p / "GOAL.md").is_file())
HOME = Path.home()
LIB = HOME / "Workspace/math/.lake/packages"


def check():
    with TemporaryDirectory() as build:
        paths = [build, *(str(p) for p in LIB.glob("*/.lake/build/lib/lean"))]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))
        reports = 0
        expected = {"Budget": 7, "Capacity": 7, "Layout": 6, "Pack": 4,
                    "Local": 7, "Product": 4, "Joint": 8}
        allowed = {"propext", "Quot.sound", "Classical.choice"}
        for name, count in expected.items():
            src = HERE if name == "Joint" else PREV
            args = [HOME/".elan/bin/lean", "-j2", "--trust=0",
                    "-DwarningAsError=true", "-R", src, "-o",
                    Path(build)/(name+".olean"), src/(name+".lean")]
            p = subprocess.run(args, cwd=ROOT/"lean", env=env, text=True,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            print(p.stdout, end="", flush=True)
            p.check_returncode()
            lines = [s for s in p.stdout.splitlines()
                     if s.startswith("'") and "axiom" in s]
            if len(lines) != count:
                raise ValueError(f"{name} printed {len(lines)} reports, expected {count}")
            for line in lines:
                if line.endswith("does not depend on any axioms"):
                    continue
                used = line.partition("depends on axioms: [")[2].removesuffix("]")
                if not set(used.split(", ")) <= allowed:
                    raise ValueError(f"Unexpected axiom report {line}")
            reports += len(lines)
        print(reports, "axiom reports")


if __name__ == "__main__":
    check()
