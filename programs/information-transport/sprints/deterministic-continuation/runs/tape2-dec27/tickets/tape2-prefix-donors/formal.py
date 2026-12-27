"""Check Donors.lean and Levels.lean at the repository toolchain and the pinned math dependencies.

Use the same mathlib checkout convention as tape2-layout-witness/formal.py.
"""
from pathlib import Path
import json
import os
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean/lean-toolchain").exists())
MATH = ROOT.parent / "math"
REV = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def check():
    libs = {}
    for dep in json.loads((MATH / "lake-manifest.json").read_text())["packages"]:
        loc = MATH / ".lake/packages" / dep["name"]
        rev = subprocess.check_output(["git", "-C", loc, "rev-parse", "HEAD"],
                                      text=True).strip()
        if rev != dep["rev"] or dep["name"] == "mathlib" and rev != REV:
            raise RuntimeError(f"Check revision of {loc}")
        libs[dep["name"]] = str(loc / ".lake/build/lib/lean")
    if "mathlib" not in libs:
        raise RuntimeError("Pinned mathlib missing")
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(libs.values()))
    lean = Path.home() / ".elan/bin/lean"
    subprocess.run([lean, "--version"], cwd=ROOT / "lean", env=env, check=True)
    for name in ("Donors.lean", "Levels.lean"):
        subprocess.run([lean, "--trust=0", "-j2", "-DwarningAsError=true", HERE / name],
                       cwd=ROOT / "lean", env=env, check=True)


if __name__ == "__main__":
    check()
