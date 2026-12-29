"""Run from the repository root with the pinned Lean installation and Mathlib."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os
import sys

root = Path.cwd()
files = Path(__file__).resolve().parent
lean = str(Path.home() / ".elan/bin/lean")
packages = Path.home() / "Workspace/math/.lake/packages"


def formal():
    libs = sorted(packages.glob("*/.lake/build/lib/lean"))
    assert libs
    common = [lean, "-j2", "--trust=0", "-DwarningAsError=true", "--root=" + str(files)]
    with TemporaryDirectory() as tmp:
        env = dict(os.environ, LEAN_PATH=os.pathsep.join([tmp] + list(map(str, libs))))
        for name in ("Formula", "Reached", "Sampler"):
            extra = ["-o", str(Path(tmp) / "Formula.olean")] if name == "Formula" else []
            r = run(common + extra + [str(files / (name + ".lean"))], cwd=root / "lean",
                    env=env, text=True, capture_output=True)
            print(r.stdout, r.stderr, end="", flush=True)
            r.check_returncode()
            if "sorryAx" in r.stdout or "sorryAx" in r.stderr:
                raise AssertionError("unexpected axiom")


if __name__ == "__main__":
    formal()
    for test in ("faces.py", "sockets.py", "examples.py"):
        run([sys.executable, "-B", str(files / test)], check=True)
    run(["node", "graph/github_math.cjs", *map(str, files.glob("*.md"))], check=True)
