"""Check the two linked Lean files in a temporary module directory."""
import os
from pathlib import Path
import subprocess as sp
import tempfile

here = Path(__file__).resolve().parent
root = Path(sp.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
math = root.parent / "math"
parent = "d9b84af06d275a6aad8e712d0c64312d7cd85b86"
source = (here.parent / "mag-target/Factor.lean").relative_to(root)
elan = Path.home() / ".elan/bin"

with tempfile.TemporaryDirectory() as folder:
    tmp = Path(folder)
    (tmp / "Factor.lean").write_bytes(
        sp.check_output(["git", "show", f"{parent}:{source}"], cwd=root))
    paths = sp.check_output([elan / "lake", "env", "printenv", "LEAN_PATH"],
                            cwd=math, text=True).strip()
    env = dict(os.environ, LEAN_PATH=folder + os.pathsep + paths)
    lean = [elan / "lean", "--trust=0", "-DwarningAsError=true"]
    sp.run([*lean, f"--root={folder}", "-o", tmp / "Factor.olean", tmp / "Factor.lean"],
           env=env, cwd=math, check=True)
    sp.run([*lean, here / "Pullback.lean"], env=env, cwd=math, check=True)
