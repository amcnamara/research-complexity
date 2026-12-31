"""Replay the five local Lean files, building a private temporary module."""

import os
from pathlib import Path
import subprocess
import tempfile

here = Path(__file__).resolve().parent
root = next(p for p in here.parents if (p / "lean/lean-toolchain").is_file())
lean = Path.home() / ".elan/bin/lean"
packages = root.parent / "math/.lake/packages"
with tempfile.TemporaryDirectory() as folder:
    paths = [folder, *map(str, packages.glob("*/.lake/build/lib/lean"))]
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))
    for name in ["Shear", "Average", "Fan", "Exposures", "Prices"]:
        args = [lean, "-j2", "--trust=0", "-DwarningAsError=true", f"--root={here}"]
        if name == "Shear":
            args.extend(["-o", Path(folder) / "Shear.olean"])
        subprocess.run([*args, here / f"{name}.lean"], check=True, env=env, cwd=root / "lean")
