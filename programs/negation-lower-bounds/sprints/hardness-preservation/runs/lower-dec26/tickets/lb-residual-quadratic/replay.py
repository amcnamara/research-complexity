"""Replay the finite real-weight comparisons and the pinned witness coloring."""
from pathlib import Path
import os
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean" / "lean-toolchain").is_file())
PACKAGES = ROOT.parent / "math/.lake/packages"
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
PIN = "66e5a839b37631e1df797e034d21fffae1f71cb0"
COLORS = HERE.parent / "lb-residual-thresholds/Colors.lean"


def replay():
    math = PACKAGES / "mathlib"
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=math).decode().strip()
    if commit != MATHLIB:
        raise ValueError(f"Expected mathlib {MATHLIB}")
    lean = str(Path.home() / ".elan/bin/lean")
    cwd = ROOT / "lean"
    subprocess.run([lean, "--version"], cwd=cwd, check=True)
    with tempfile.TemporaryDirectory() as build:
        path = [build] + [str(p.resolve()) for p in PACKAGES.glob("*/.lake/build/lib/lean")
                          if p.is_dir()]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(path))
        tmp = Path(build)
        (tmp / "Colors.lean").write_bytes(subprocess.check_output(
            ["git", "show", f"{PIN}:{COLORS.relative_to(ROOT)}"], cwd=ROOT))
        for name in ["Cap", "Colors", "Levels", "Common"]:
            file = tmp / f"{name}.lean"
            if name != "Colors":
                file.write_bytes((HERE / file.name).read_bytes())
            subprocess.run([lean, "--trust=0", "-t0", "-DwarningAsError=true",
                            f"--root={tmp}", "-o", str(file.with_suffix(".olean")), str(file)],
                           cwd=cwd, env=env, check=True)


if __name__ == "__main__":
    replay()
