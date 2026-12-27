"""Replay the local Lean lemmas with disposable module files."""

from hashlib import sha256
import os
from pathlib import Path
import subprocess
import tempfile

here = Path(__file__).resolve().parent
prior = here.parent / "l2-entries" / "Dispatch.lean"
assert sha256(prior.read_bytes()).hexdigest() == (
    "6167d6aeec64c9cc600bb69d7e92efe25fc6ee3df52e16fbb050fe1e1a04377b")
workspace = next(p for p in here.parents if (p / "lean/lean-toolchain").is_file())
lean = Path.home() / ".elan/bin/lean"

with tempfile.TemporaryDirectory() as temp:
    for src in [here / "Network.lean", prior, here / "Many.lean"]:
        subprocess.run([lean, "-R", src.parent, "--trust=0", "-DwarningAsError=true",
                        "-o", Path(temp) / (src.stem + ".olean"), src],
                       cwd=workspace / "lean", env=dict(os.environ, LEAN_PATH=temp),
                       check=True)
