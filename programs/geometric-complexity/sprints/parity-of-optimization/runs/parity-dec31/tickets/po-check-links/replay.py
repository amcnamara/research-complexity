"""Replay the scoped files at the review pin, then this independent CHECK.

Run with python3 -B from anywhere in the checkout. The only parent reads
are git show calls. Staged sources and the imported olean are temporary.
"""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip())
PIN = "a26e48e62af5f5ad6736d319aa60dae345e6cdfc"
PARENT = "programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-links"
COUNTS_SHA256 = "ec111920d67232545d3f61d1f648244eae32224a98b59d5db3fdfae5a48c6273"
LEAN = Path.home() / ".elan/bin/lean"
MODULES = ("Separation", "Weights", "LocalMask", "Propagation", "Residual", "Lists")
SCRIPTS = ("paths", "lists", "counts")


def pinned(name):
    return subprocess.check_output(
        ["git", "show", f"{PIN}:{PARENT}/{name}"], cwd=ROOT)


def replay(tmp, incidence_only):
    libs = sorted((ROOT.parent / "math/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, [tmp, *libs])))
    cmd = [LEAN, "-j2", "--trust=0", "-DwarningAsError=true"]

    def check(*args, source=None):
        subprocess.run([*cmd, *args], cwd=ROOT / "lean", input=source, env=env, check=True)

    if not incidence_only:
        for name in ("switch", "components", *SCRIPTS):
            (tmp / f"{name}.py").write_bytes(pinned(f"{name}.py"))
        for name in SCRIPTS:
            subprocess.run([sys.executable, "-B", name + ".py"], cwd=tmp, check=True)
        for name in MODULES:
            check("--stdin", source=pinned(name + ".lean"))
        check(HERE / "Links.lean")
        subprocess.run([sys.executable, "-B", HERE / "controls.py"], cwd=tmp, check=True)

    data = pinned("Counts.lean")
    if hashlib.sha256(data).hexdigest() != COUNTS_SHA256:
        raise ValueError("Wrong counting module")
    src = tmp / "PinnedCounts.lean"
    src.write_bytes(data)
    check(f"--root={tmp}", "-o", tmp / "PinnedCounts.olean", src)
    check(HERE / "Incidence.lean")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--incidence-only", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as scratch:
        replay(Path(scratch), args.incidence_only)
