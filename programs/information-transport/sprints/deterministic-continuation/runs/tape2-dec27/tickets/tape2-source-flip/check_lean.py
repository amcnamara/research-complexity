"""Check Pins against the two earlier circuit and substitution proofs."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

ticket = Path(__file__).resolve().parent
root = ticket.parents[7]
loss = ticket.parent / "tape2-source/Loss.lean"
saturate = (root / "programs/hardness-magnification/sprints/locality-barrier/"
            "runs/mag-dec27/tickets/mag-merge-feedback/Saturate.lean")
lean = [Path.home()/".elan/bin/lean", "--trust=0", "-DwarningAsError=true"]

with TemporaryDirectory() as build:
    for source in (loss, saturate, ticket/"Pins.lean"):
        subprocess.run([*lean, f"--root={source.parent}", "-o",
                        f"{build}/{source.stem}.olean", source],
                       cwd=root/"lean", check=True,
                       env={**os.environ, "LEAN_PATH": build})
