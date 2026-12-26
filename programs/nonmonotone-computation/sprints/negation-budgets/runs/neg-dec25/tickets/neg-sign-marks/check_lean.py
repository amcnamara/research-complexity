"""Run from a checkout with its pinned lean/ toolchain and lean on PATH."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os

here = Path(__file__).resolve().parent
source = here.with_name("neg-sign-sound") / "Transfer.lean"
root = next(p for p in here.parents if (p / "lean/lean-toolchain").is_file())
flags = ["lean", "--trust=0", "-DwarningAsError=true"]

with TemporaryDirectory() as tmp:
    run([*flags, f"--root={source.parent}", "-o", Path(tmp) / "Transfer.olean",
         source], cwd=root / "lean", check=True)
    run([*flags, here / "Rigidity.lean"], cwd=root / "lean", check=True,
        env={**os.environ, "LEAN_PATH": tmp})
