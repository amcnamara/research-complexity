"""Run the finite checks, both Lean files and Markdown preflight from the checkout."""

import os
from pathlib import Path
import shutil
import subprocess
import sys


HERE = Path(__file__).resolve().parent
ALIGNMENT = "7a90f360e315e162395dee9d4dfa0d8aa5231bf7"


def main():
    root = Path(subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip())
    test = (HERE.parent.parent / "reports" / "paired-cuts.py").relative_to(root)
    aligned = subprocess.check_output(["git", "show", f"{ALIGNMENT}:{test.as_posix()}"],
                                      cwd=root)
    subprocess.run([sys.executable, "-EB", "-"], input=aligned, cwd=HERE, check=True)
    for source in ("check.py", "maps.py"):
        subprocess.run([sys.executable, "-EB", HERE / source], cwd=HERE, check=True)
    lean = Path(os.environ.get("ELAN_HOME", Path.home() / ".elan")) / "bin/lean"
    if not lean.exists():
        lean = shutil.which("lean")
        if not lean:
            raise SystemExit("Install the toolchain named in lean/lean-toolchain.")
    subprocess.run([lean, "--version"], cwd=root / "lean", check=True)
    for source in ("Groups.lean", "Replay.lean"):
        subprocess.run([lean, "-t", "0", "-DwarningAsError=true", HERE / source],
                       cwd=root / "lean", check=True)
    subprocess.run(["node", "graph/github_math.cjs", *sorted(HERE.glob("*.md"))],
                   cwd=root, check=True)


if __name__ == "__main__":
    main()
