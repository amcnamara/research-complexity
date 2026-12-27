"""Replay both finite checks and the Lean lemmas in a full checkout."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent
PARENT = "597c14ed1efc2016ca3a85d33b982768adb7ea3b"


def main():
    for source in ("order.py", "boxes.py"):
        subprocess.run([sys.executable, "-EB", HERE / source], cwd=HERE, check=True)

    root = Path(subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip())
    visit = (HERE.parent / "tape-reuse" / "Visit.lean").relative_to(root)
    lean = Path(os.environ.get("ELAN_HOME", Path.home() / ".elan")) / "bin/lean"
    if not lean.exists():
        lean = shutil.which("lean")
        if not lean:
            raise SystemExit("Install the toolchain named in lean/lean-toolchain.")

    def run(*args, **kwargs):
        subprocess.run([lean, *args], cwd=root / "lean", check=True, **kwargs)

    run("--version")
    with tempfile.TemporaryDirectory() as tmp:
        parent = Path(tmp) / "Visit.lean"
        parent.write_bytes(subprocess.check_output(
            ["git", "show", f"{PARENT}:{visit.as_posix()}"], cwd=root))
        run("--root=" + tmp, "-o", parent.with_suffix(".olean"), parent)
        run(HERE / "Order.lean", env=dict(os.environ, LEAN_PATH=tmp))


if __name__ == "__main__":
    main()
