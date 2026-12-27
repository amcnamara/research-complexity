"""Check the endpoint, window and adjacent-pair lemmas with the repository's Lean and sibling Mathlib pins."""
import json
import os
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean" / "lean-toolchain").is_file())
MATH = ROOT.parent / "math"
REV = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def main():
    packages = json.loads((MATH / "lake-manifest.json").read_text())["packages"]
    libraries = {}
    for package in packages:
        name = package["name"]
        directory = MATH / ".lake" / "packages" / name
        actual = subprocess.check_output(
            ["git", "-C", directory, "rev-parse", "HEAD"], text=True
        ).strip()
        if actual != package["rev"] or (name == "mathlib" and actual != REV):
            raise ValueError(f"Unexpected {name} revision {actual}")
        libraries[name] = str(directory / ".lake" / "build" / "lib" / "lean")
    if "mathlib" not in libraries:
        raise ValueError("Missing Mathlib")
    lean = Path.home() / ".elan" / "bin" / "lean"
    checks = [["--version"]]
    for source in ("Endpoints.lean", "Windows.lean", "Pairs.lean"):
        checks.append(["-j2", "-DwarningAsError=true", HERE / source])
    for args in checks:
        subprocess.run(
            [lean, *args], cwd=ROOT / "lean", check=True,
            env=dict(os.environ, LEAN_PATH=os.pathsep.join(libraries.values()))
        )


if __name__ == "__main__":
    main()
