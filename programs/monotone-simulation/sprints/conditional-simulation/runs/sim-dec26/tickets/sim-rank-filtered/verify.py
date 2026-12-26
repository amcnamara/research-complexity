"""Build the pinned dependency in a temporary directory for the local proofs."""
import os
from pathlib import Path
import subprocess
import tempfile

ticket = Path(__file__).resolve().parent
prior = ticket.parent / "sim-rank-induced"
repo = next(p for p in ticket.parents if (p / "research/board.py").is_file())
math = repo.parent / "math"
lake = Path.home() / ".elan/bin/lake"
commit = "fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0"
pin = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def run(*args, env=None):
    subprocess.run(args, cwd=math, env=env, check=True)


if __name__ == "__main__":
    version = subprocess.check_output(
        ["git", "rev-parse", "--verify", "HEAD"], cwd=math/".lake/packages/mathlib",
        text=True).strip()
    assert version == pin
    source = prior / "Balance.lean"
    assert source.read_bytes() == subprocess.check_output(
        ["git", "show", commit+":"+str(source.relative_to(repo))], cwd=repo)
    run(lake, "env", "lean", "--version")
    with tempfile.TemporaryDirectory() as tmp:
        flags = [lake, "env", "lean", "--trust=0", "-DwarningAsError=true"]
        run(*flags, "--root="+str(prior), "-o", Path(tmp)/"Balance.olean", source)
        run(*flags, ticket/"Protected.lean", env={**os.environ, "LEAN_PATH": tmp})
    run(*flags, ticket/"Split.lean")
    run(*flags, ticket/"Direct.lean")
