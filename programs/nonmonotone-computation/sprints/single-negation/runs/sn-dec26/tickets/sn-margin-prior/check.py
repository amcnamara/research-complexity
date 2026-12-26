"""Reproduce from this repository with Python 3.10+ and the built Mathlib project.

Use MATHLIB_PROJECT to specify a different checkout of the same version.
No installation, project build or network access is performed here.
"""
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = Path(sp.check_output(["git", "rev-parse", "--show-toplevel"],
                            cwd=HERE, text=True).strip())
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
STRICT = "f44425c942e7430204e523885aee20354b2731c2"
OLDER = (HERE.parent / "sn-strict-success").relative_to(ROOT)
SOURCES = {
    "Three.lean": "cb87c9e6941bba5a733d2ab25d3d78d42112a9ebd84f745616ee2d20285f59a4",
    "Support.lean": "a465a24a1184b6580f367684ef2b21e87b0bce790c16d2466c88aed5828177b0",
    "controls.py": "315574aa8597692c2b207816b2b68d309d4d0da8faceafcaf25e3a73f7e2dd5b",
    "cells.py": "d60a58e18fc95de7639960d99d9dc23a229d4bb9704a2ae9b29129aaa9b3db64",
}


def recheck(directory):
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    for name, digest in SOURCES.items():
        content = sp.check_output(["git", "show", f"{STRICT}:{OLDER / name}"], cwd=ROOT)
        assert sha256(content).hexdigest() == digest
        (directory / name).write_bytes(content)
    print("Verified strict-success source hashes at", STRICT, flush=True)
    for script in (HERE / "score.py", HERE / "residual.py", HERE / "control.py",
                   directory / "controls.py", directory / "cells.py"):
        print(script.name, flush=True)
        sp.run([sys.executable, "-I", "-B", str(script)], cwd=directory, check=True)

    env = os.environ.copy()
    env["PATH"] = str(Path.home() / ".elan/bin") + os.pathsep + env["PATH"]
    env.pop("LEAN_PATH", None)
    project = Path(env.get("MATHLIB_PROJECT", ROOT.parent / "math")).resolve()

    def read(*cmd):
        return sp.check_output(cmd, cwd=project, text=True, env=env).strip()

    lib = ".lake/packages/mathlib"
    assert read("git", "-C", lib, "rev-parse", "HEAD") == MATHLIB
    assert not read("git", "-C", lib, "status", "--porcelain", "--untracked-files=no")
    paths = read("lake", "env", "printenv", "LEAN_PATH").split(os.pathsep)
    env["LEAN_PATH"] = os.pathsep.join(path for path in paths if path and
                                      (project / path).resolve() != project / ".lake/build/lib/lean")
    version = read("lean", "--version")
    assert "version 4.19.0," in version
    print(version, MATHLIB, flush=True)
    for root, name, count in [(HERE, "Pair", 9), (HERE, "Residual", 4),
                              (HERE, "Pivots", 3), (HERE, "Average", 2),
                              (directory, "Three", 6), (directory, "Support", 4)]:
        log = read("lean", "--trust=0", "-DwarningAsError=true", "-j", "3",
                   "--root=" + str(root), str(root / (name + ".lean")))
        print(name, log, sep="\n", flush=True)
        reports = re.findall(r"depends on axioms: \[([^\]]*)\]", log)
        assert len(reports) + log.count("does not depend on any axioms") == count
        assert all(set(line.split(", ")) <= {"propext", "Classical.choice", "Quot.sound"}
                   for line in reports)
        assert "sorry" not in log
    print("Axiom reports verified for 18 local and 10 replayed declarations.")


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        recheck(Path(temp))
