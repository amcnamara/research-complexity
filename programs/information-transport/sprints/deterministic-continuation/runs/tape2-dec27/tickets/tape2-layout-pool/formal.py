"""Check the pool lemmas using the dependency checks of tape2-layout-uniform at 44be4971d."""
import json
import os
from pathlib import Path
import subprocess


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean/lean-toolchain").exists())
MATH = ROOT.parent / "math"
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def paths():
    manifest = json.loads((MATH / "lake-manifest.json").read_text())
    libs = {}
    for spec in manifest["packages"]:
        loc = MATH / ".lake/packages" / spec["name"]
        rev = subprocess.check_output(["git", "-C", loc, "rev-parse", "HEAD"], text=True).strip()
        if rev != spec["rev"]:
            raise RuntimeError(f"Unpinned dependency at {spec['name']}")
        libs[spec["name"]] = rev, str(loc / ".lake/build/lib/lean")
    if libs["mathlib"][0] != MATHLIB:
        raise RuntimeError("Wrong Mathlib revision")
    return os.pathsep.join(p for _, p in libs.values())


def main():
    lean = Path.home() / ".elan/bin/lean"
    env = dict(os.environ, LEAN_PATH=paths())
    subprocess.run([lean, "--version"], cwd=ROOT / "lean", check=True, env=env)
    for name in sorted(HERE.glob("*.lean")):
        subprocess.run([lean, "--trust=0", "-j2", "-DwarningAsError=true", name],
                       cwd=ROOT / "lean", check=True, env=env)


if __name__ == "__main__":
    main()
