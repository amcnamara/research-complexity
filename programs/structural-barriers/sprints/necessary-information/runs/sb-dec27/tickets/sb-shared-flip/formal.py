"""Check the proofs for the paired observation, the ideal repairs and the lower bound."""
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean" / "lean-toolchain").is_file())
MATH = ROOT.parent / "math"
PIN = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
EARLY = "d6d6c78e1423a5b60b4fc7868c0fd497917ae8a4"
PARENT = "31c1472666f2d06408606a4431f8c928f026d211"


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
    parent = HERE.parent.relative_to(ROOT) / "sb-circular-menu" / "CircularMenu.lean"
    early = HERE.parent.relative_to(ROOT) / "sb-early-parity" / "EarlyParity.lean"
    with TemporaryDirectory() as folder:
        tmp = Path(folder)
        original = tmp / "CircularMenu.lean"
        original.write_bytes(subprocess.check_output(
            ["git", "show", f"{PARENT}:{parent}"], cwd=ROOT))
        independent = tmp / "EarlyParity.lean"
        independent.write_bytes(subprocess.check_output(
            ["git", "show", f"{EARLY}:{early}"], cwd=ROOT))
        opts = ["-j2", "-t0", "-DwarningAsError=true"]
        for args in (
            ["--version"],
            [*opts, f"--root={tmp}", "-o", tmp / "CircularMenu.olean", original],
            [*opts, f"--root={tmp}", "-o", tmp / "EarlyParity.olean", independent],
            [*opts, HERE / "SharedFlip.lean"],
        ):
            subprocess.run(
                [lean, *args], cwd=ROOT / "lean",
                env=dict(os.environ, LEAN_PATH=os.pathsep.join([folder, *libraries])),
                check=True,
            )


if __name__ == "__main__":
    main()
