"""Compile only the pinned dependencies and the local lemmas, without build residue."""

from hashlib import sha256
import os
from pathlib import Path
import subprocess
import tempfile

here = Path(__file__).resolve().parent
prior = here.parent
deps = [
    (prior / "l2-rewire/Network.lean",
     "b4e1e7e49d7ab5e2d1279311ad9786615b1b620167c3d9cb195a2d8753c4f307"),
]
for path, digest in deps:
    assert sha256(path.read_bytes()).hexdigest() == digest

workspace = next(p for p in here.parents if (p / "lean/lean-toolchain").is_file())
lean = Path.home() / ".elan/bin/lean"
sources = [p for p, _ in deps] + [here / "Support.lean"]
with tempfile.TemporaryDirectory() as temp:
    for path in sources:
        subprocess.run([lean, "-R", path.parent, "--trust=0", "-DwarningAsError=true",
                        "-o", Path(temp) / (path.stem + ".olean"), path],
                       cwd=workspace / "lean", env=dict(os.environ, LEAN_PATH=temp),
                       check=True)
