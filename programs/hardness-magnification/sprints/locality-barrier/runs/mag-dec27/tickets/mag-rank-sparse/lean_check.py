"""Compile pinned inputs and the sparse cubic rank files outside the working tree."""
import os
from pathlib import Path
import subprocess as sp
import tempfile

here = Path(__file__).resolve().parent
root = Path(sp.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
math = root.parent / "math"
parents = [
    ("d9b84af06d275a6aad8e712d0c64312d7cd85b86", "mag-target", "Factor"),
    ("ba9ede2a25a3908673d35983e00a8fe0a10d6563", "mag-rank-shared", "Pullback"),
    ("f65c4dacc7d22c2024841aa15e24883c920fb073", "mag-rank-quadratic", "Expansion"),
]
elan = Path.home() / ".elan/bin"

with tempfile.TemporaryDirectory() as folder:
    tmp = Path(folder)
    paths = sp.check_output([elan / "lake", "env", "printenv", "LEAN_PATH"],
                            cwd=math, text=True).strip()
    env = dict(os.environ, LEAN_PATH=folder + os.pathsep + paths)
    lean = [elan / "lean", "--trust=0", "-DwarningAsError=true"]
    for commit, ticket, name in parents:
        source = (here.parent / ticket / f"{name}.lean").relative_to(root)
        file = tmp / f"{name}.lean"
        file.write_bytes(sp.check_output(["git", "show", f"{commit}:{source}"], cwd=root))
        sp.run([*lean, f"--root={folder}", "-o", tmp / f"{name}.olean", file],
               env=env, cwd=math, check=True)
    for name in ("Clip.lean", "Overflow.lean"):
        sp.run([*lean, here / name], env=env, cwd=math, check=True)
