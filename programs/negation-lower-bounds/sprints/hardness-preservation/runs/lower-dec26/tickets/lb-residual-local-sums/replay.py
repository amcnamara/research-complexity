"""Build the local-sum lemmas and replay the exact upstream Lean sources."""
import os
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean/lean-toolchain").is_file())
PACKAGES = ROOT.parent / "math/.lake/packages"
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
WEIGHTS = "832d2e807d0c0bb2495e82f0fe7d956a94c3f8b8"
UPSTREAM = {
    "Cap": ("quadratic", WEIGHTS),
    "Levels": ("quadratic", WEIGHTS),
    "Colors": ("thresholds", "66e5a839b37631e1df797e034d21fffae1f71cb0"),
    "Extract": ("local", "1167e4436ba37a1a27d7ac304337ff5c72258843"),
}


def source(name):
    if name not in UPSTREAM:
        return (HERE / (name + ".lean")).read_bytes()
    ticket, commit = UPSTREAM[name]
    path = HERE.parent / ("lb-residual-" + ticket) / (name + ".lean")
    return subprocess.check_output(["git", "show", f"{commit}:{path.relative_to(ROOT)}"], cwd=ROOT)


def replay(names):
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=PACKAGES / "mathlib")
    if rev.decode().strip() != MATHLIB:
        raise ValueError("Unexpected mathlib revision")
    lean = str(Path.home() / ".elan/bin/lean")
    cwd = ROOT / "lean"
    subprocess.run([lean, "--version"], cwd=cwd, check=True)
    with tempfile.TemporaryDirectory() as build:
        paths = [build] + [str(p.resolve()) for p in PACKAGES.glob("*/.lake/build/lib/lean")
                           if p.is_dir()]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))
        for name in names:
            file = Path(build) / (name + ".lean")
            file.write_bytes(source(name))
            subprocess.run([lean, "--trust=0", "-t0", "-DwarningAsError=true", f"--root={build}",
                            "-o", str(file.with_suffix(".olean")), str(file)],
                           cwd=cwd, env=env, check=True)


if __name__ == "__main__":
    replay([*UPSTREAM, "Envelope", "Groups", "Readers"])
