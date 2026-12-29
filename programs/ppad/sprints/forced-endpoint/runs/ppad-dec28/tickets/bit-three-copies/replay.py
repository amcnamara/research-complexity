"""Replay the ticket's finite checks and compile its local Lean modules."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def replay():
    here = Path(__file__).resolve().parent
    for script in ("channel_check.py", "banks_check.py", "overlay.py"):
        subprocess.run([sys.executable, "-B", script], check=True, cwd=here)
    project = next(p / "lean" for p in here.parents if (p / "lean/lean-toolchain").is_file())
    lean = shutil.which("lean") or Path.home() / ".elan/bin/lean"
    prefix = subprocess.check_output([lean, "--print-prefix"], cwd=project, text=True)
    binary = Path(prefix.strip()) / "bin/lean"
    subprocess.run([binary, "--version"], check=True)
    with tempfile.TemporaryDirectory() as obj:
        for name in ("Channel", "Banks", "Crossing", "Eight"):
            subprocess.run([binary, "-o", Path(obj) / (name + ".olean"), name + ".lean"],
                           env=dict(os.environ, LEAN_PATH=obj), cwd=here, check=True)


if __name__ == "__main__":
    replay()
