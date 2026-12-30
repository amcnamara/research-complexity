"""Replay from a clean checkout using the pinned toolchain and adjacent Mathlib."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def verify():
    here = Path(__file__).resolve().parent
    root = next(d for d in here.parents if (d/"harness"/"README.md").is_file())
    parent = here.parent/"full-reading"
    pin = "5d05c21279c8f12e482f4054f6b169ffebb8042c"
    old = parent/"Strict.lean"
    baseline = subprocess.check_output(
        ["git", "show", f"{pin}:{old.relative_to(root)}"], cwd=root)
    if old.read_bytes() != baseline:
        raise ValueError("The imported Strict.lean differs from the pinned revision")
    for name in ("checks.py", "polygons.py"):
        subprocess.run([sys.executable, "-B", here/name], cwd=root, check=True)
    lean = Path.home()/".elan/bin/lean"
    packages = root.parent/"math"/".lake"/"packages"
    with tempfile.TemporaryDirectory(dir=here) as tmp:
        libs = [str(p) for p in packages.glob("*/.lake/build/lib/lean")]

        def check(*args):
            out = subprocess.check_output(
                [lean, "-j", "2", "--trust=0", "-DwarningAsError=true", *args],
                cwd=root/"lean", env=dict(os.environ, LEAN_PATH=os.pathsep.join([tmp, *libs])),
                encoding="utf-8", stderr=subprocess.STDOUT)
            print(out, end="")
            if "sorryAx" in out:
                raise ValueError("Unproved premise reported in axiom list")

        try:
            check(f"--root={parent}", "-o", Path(tmp)/"Strict.olean", old)
            check(here/"Join.lean")
            check(here/"Packing.lean")
            check(here/"Histories.lean")
        except subprocess.CalledProcessError as exc:
            print(exc.output, file=sys.stderr)
            raise
    subprocess.run(["node", "graph/github_math.cjs", *sorted(here.glob("*.md"))],
                   cwd=root, check=True)


if __name__ == "__main__":
    verify()
