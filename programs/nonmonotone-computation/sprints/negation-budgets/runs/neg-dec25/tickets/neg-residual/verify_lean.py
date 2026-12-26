"""From the repository root, rebuild the matching dependency and the ticket lemmas."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

ticket = Path(__file__).resolve().parent
root = Path.cwd()
build = root / "lean"
assert (build / "lean-toolchain").read_text().strip() == "leanprover/lean4:v4.19.0"
lean = Path.home() / ".elan/bin/lean"
flags = ["-t0", "-DwarningAsError=true"]


def check(*args):
    process = subprocess.run([lean, *args], cwd=build, check=True, env=env,
                             stdout=subprocess.PIPE, text=True)
    print(process.stdout, end="")
    assert "sorryAx" not in process.stdout
    for line in process.stdout.splitlines():
        if "depends on axioms:" in line:
            names = line.split("[", 1)[1].split("]", 1)[0].split(", ")
            assert set(names) <= {"propext", "Classical.choice", "Quot.sound"}


with TemporaryDirectory() as out:
    env = dict(os.environ, LEAN_PATH=out)
    check("--version")
    check(*flags, "-o", Path(out) / "UnmatchedRowsAndColumns.olean",
          "UnmatchedRowsAndColumns.lean")
    check(*flags, ticket / "Frozen.lean")
    check(*flags, ticket / "Panels.lean")
    check(*flags, ticket / "Ballots.lean")
