"""Recheck the local files from the checkout. No downloads or solver calls.

Adapted from sn-proof-deficit/check.py at 80e5dd1911e2ac2ce7ebef117a2b09b966783c68.
Requires Python 3.10+ and the built sibling math project, or MATHLIB_PROJECT
pointing to an equivalent built checkout. External papers and source comparisons
are not rebuilt by this script.
"""
import os
from pathlib import Path
import re
import subprocess as sp
import sys

HERE = Path(__file__).resolve().parent
ROOT = Path(sp.check_output(["git", "rev-parse", "--show-toplevel"],
                            cwd=HERE, text=True).strip())
PIN = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def recheck():
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    for test in ("fixed", "local", "layers", "groups"):
        print(test + ".py", flush=True)
        sp.run([sys.executable, "-I", "-B", "-W", "error", str(HERE / (test + ".py"))],
               cwd=HERE, check=True)

    env = os.environ.copy()
    env["PATH"] = str(Path.home() / ".elan/bin") + os.pathsep + env["PATH"]
    env.pop("LEAN_PATH", None)
    project = Path(env.get("MATHLIB_PROJECT", ROOT.parent / "math")).resolve()

    def read(*cmd):
        return sp.check_output(cmd, cwd=project, text=True, env=env).strip()

    lib = ".lake/packages/mathlib"
    assert read("git", "-C", lib, "rev-parse", "HEAD") == PIN
    assert not read("git", "-C", lib, "status", "--porcelain", "--untracked-files=no")
    paths = read("lake", "env", "printenv", "LEAN_PATH").split(os.pathsep)
    env["LEAN_PATH"] = os.pathsep.join(path for path in paths if path and
                                      (project / path).resolve() != project / ".lake/build/lib/lean")
    version = read("lean", "--version")
    assert "version 4.19.0," in version
    print(version, PIN, flush=True)
    counts = {"Charge": 2, "Boundary": 7}
    for name, count in counts.items():
        log = read("lean", "--trust=0", "-DwarningAsError=true", "-j", "3",
                   "--root=" + str(HERE), str(HERE / (name + ".lean")))
        print(name, log, sep="\n", flush=True)
        reports = re.findall(r"depends on axioms: \[([^\]]*)\]", log)
        assert len(reports) + log.count("does not depend on any axioms") == count
        assert all(set(line.split(", ")) <= {"propext", "Classical.choice", "Quot.sound"}
                   for line in reports)
        assert "sorry" not in log
    print(sum(counts.values()), "local axiom reports checked.")


if __name__ == "__main__":
    recheck()
