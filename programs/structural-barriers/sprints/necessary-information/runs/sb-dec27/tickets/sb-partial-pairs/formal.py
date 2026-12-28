"""Check the partner list and weighted coverage bounds with pinned Lean and Mathlib."""
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean" / "lean-toolchain").is_file())
MATH = ROOT.parent / "math"
PIN = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def main():
    toolchain = (ROOT / "lean" / "lean-toolchain").read_text().strip()
    if toolchain != "leanprover/lean4:v4.19.0" or (
        MATH / "lean-toolchain"
    ).read_text().strip() != toolchain:
        raise RuntimeError("unexpected Lean toolchain")
    packages = json.loads((MATH / "lake-manifest.json").read_text())["packages"]
    if not any(p["name"] == "mathlib" and p["rev"] == PIN for p in packages):
        raise RuntimeError("unexpected Mathlib manifest")
    libraries = []
    for package in packages:
        path = MATH / ".lake" / "packages" / package["name"]
        revision = subprocess.check_output(
            ["git", "-C", str(path), "rev-parse", "HEAD"], text=True
        ).strip()
        if revision != package["rev"]:
            raise RuntimeError(f"unexpected revision for {package['name']}")
        libraries.append(str(path / ".lake" / "build" / "lib" / "lean"))
    lean = Path.home() / ".elan" / "bin" / "lean"
    opts = ["-j2", "-t0", "-DwarningAsError=true"]
    with TemporaryDirectory() as folder:
        source = Path(folder) / "ExposedFibreSquares.lean"
        source.write_bytes(subprocess.check_output([
            "git", "show", "b40fa39687c000cd8f0f21051eefb8c6954ebf01:lean/ExposedFibreSquares.lean"
        ], cwd=ROOT))
        for args in (
            ["--version"],
            [*opts, f"--root={folder}", "-o", source.with_suffix(".olean"), source],
            [*opts, HERE / "PartialPairs.lean"],
        ):
            subprocess.run(
                [lean, *args], cwd=ROOT / "lean",
                env=dict(os.environ, LEAN_PATH=os.pathsep.join([folder, *libraries])),
                check=True,
            )


if __name__ == "__main__":
    main()
