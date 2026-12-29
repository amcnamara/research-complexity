"""Run the finite checks, then build the Lean imports in a temporary directory."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def replay():
    here = Path(__file__).resolve().parent
    for script in ("role_check.py", "switch_check.py"):
        subprocess.run([sys.executable, "-B", script], check=True, cwd=here)

    project = next(p / "lean" for p in here.parents if (p / "lean/lean-toolchain").is_file())
    lean = shutil.which("lean") or Path.home() / ".elan/bin/lean"
    prefix = subprocess.check_output([lean, "--print-prefix"], cwd=project, text=True)
    binary = Path(prefix.strip()) / "bin/lean"
    subprocess.run([binary, "--version"], check=True)
    with tempfile.TemporaryDirectory() as temp:
        for name in ("Roles", "Switch", "Target"):
            subprocess.run([binary, "-o", Path(temp) / (name + ".olean"), name + ".lean"],
                           cwd=here, check=True)
        subprocess.run([binary, "Bridge.lean"], cwd=here,
                       env=dict(os.environ, LEAN_PATH=temp), check=True)


if __name__ == "__main__":
    replay()
