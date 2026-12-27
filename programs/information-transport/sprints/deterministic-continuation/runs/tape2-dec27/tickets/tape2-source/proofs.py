"""Build the two proof files with the repository's Lean pin."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

ticket = Path(__file__).resolve().parent
lean = [Path.home()/".elan/bin/lean", "--trust=0", "-DwarningAsError=true",
        f"--root={ticket}"]
where = ticket.parents[7] / "lean"
with TemporaryDirectory() as build:
    subprocess.run([*lean, "-o", f"{build}/Loss.olean", ticket/"Loss.lean"],
                   check=True, cwd=where)
    subprocess.run([*lean, ticket/"Axes.lean"], check=True,
                   env={**os.environ, "LEAN_PATH": build}, cwd=where)
