"""Replay Lean in a temporary build directory with the pinned toolchain."""

from pathlib import Path
import os
import subprocess
import tempfile

here = Path(__file__).resolve().parent
root = next(p for p in here.parents if (p / "lean/lean-toolchain").is_file())
lean = [str(Path.home() / ".elan/bin/lean"), "--trust=0", "-DwarningAsError=true",
        "--root=" + str(here)]
with tempfile.TemporaryDirectory() as build:
    subprocess.run([*lean, "-o", f"{build}/Masks.olean", str(here / "Masks.lean")],
                   cwd=root / "lean", check=True)
    subprocess.run([*lean, str(here / "Trace.lean")], cwd=root / "lean", check=True,
                   env=dict(os.environ, LEAN_PATH=build))
