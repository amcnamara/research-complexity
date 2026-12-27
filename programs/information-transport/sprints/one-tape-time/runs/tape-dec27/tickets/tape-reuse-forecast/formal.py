"""Check the signed, sampling and distance lemmas using the sibling math checkout."""
import json
import os
import pathlib
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean/lean-toolchain").is_file())
MATH = ROOT.parent / "math"
MANIFEST = json.loads((MATH / "lake-manifest.json").read_text())
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"

def main():
    libs = []
    found = False
    for pkg in MANIFEST["packages"]:
        package = MATH / ".lake/packages" / pkg["name"]
        rev = subprocess.check_output(
            ["git", "-C", str(package), "rev-parse", "HEAD"], text=True
        ).strip()
        if rev != pkg["rev"]:
            raise ValueError(pkg["name"])
        if pkg["name"] == "mathlib":
            if rev != MATHLIB:
                raise ValueError(rev)
            found = True
        libs.append(str(package / ".lake/build/lib/lean"))
    if not found:
        raise ValueError("mathlib missing")
    lean = pathlib.Path.home() / ".elan/bin/lean"
    for args in (["--version"], *(["-t0", "-j2", "-DwarningAsError=true", str(HERE / f)] for f in ("Offset.lean", "Sign.lean", "Distance.lean"))):
        subprocess.run([str(lean), *args], check=True, cwd=ROOT / "lean",
                       env=dict(os.environ, LEAN_PATH=os.pathsep.join(libs)))


if __name__ == "__main__":
    main()
