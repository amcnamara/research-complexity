"""Check the published dependency, masked comparison and incident capacity."""
import os
from pathlib import Path
import subprocess
import tempfile

ticket = Path(__file__).resolve().parent
root = next(p for p in ticket.parents if (p/"research/board.py").is_file())
math = root.parent/"math"
lake = Path.home()/".elan/bin/lake"
pin = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
revision = "bbd8f75eed4ba85554c74391dbefc7055ccb41d6"


def check(*args, env=None):
    subprocess.run([lake, "env", "lean", *args], env=env, cwd=math, check=True)


if __name__ == "__main__":
    assert subprocess.check_output(["git", "rev-parse", "--verify", "HEAD"],
        cwd=math/".lake/packages/mathlib", text=True).strip() == pin
    dep = ticket/"Survival.lean"
    assert dep.read_bytes() == subprocess.check_output(
        ["git", "show", revision+":"+str(dep.relative_to(root))], cwd=root)
    check("--version")
    flags = ["--trust=0", "-DwarningAsError=true"]
    with tempfile.TemporaryDirectory() as tmp:
        check(*flags, "--root="+str(ticket), "-o", Path(tmp)/"Survival.olean", dep)
        check(*flags, ticket/"Orders.lean", env={**os.environ, "LEAN_PATH": tmp})
        check(*flags, ticket/"Capacity.lean")
