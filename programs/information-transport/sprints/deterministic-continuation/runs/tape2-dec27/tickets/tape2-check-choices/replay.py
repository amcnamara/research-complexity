"""Replay this review against Loss.lean from the exact SOURCE revision."""
from pathlib import Path
import os
import subprocess
import sys
from tempfile import TemporaryDirectory


PIN = "c84c83f65b2f928ee26f1b5ff192483c34b193fa"
HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True
).strip())
SOURCE = (HERE.parent / "tape2-source" / "Loss.lean").relative_to(ROOT)
LEAN = [Path.home() / ".elan/bin/lean", "--trust=0", "-t0", "-j2", "-DwarningAsError=true"]


def main():
    for test in ("labels.py", "visits.py"):
        subprocess.run([sys.executable, "-B", HERE / test], cwd=HERE, check=True)
    with TemporaryDirectory() as directory:
        temp = Path(directory)
        source = temp / "Loss.lean"
        source.write_bytes(subprocess.check_output(
            ["git", "show", f"{PIN}:{SOURCE.as_posix()}"], cwd=ROOT
        ))
        env = dict(os.environ, LEAN_PATH=directory)
        for args in (
            [f"--root={temp}", "-o", temp / "Loss.olean", source],
            [f"--root={HERE}", HERE / "Raise.lean"],
            [f"--root={HERE}", HERE / "Cover.lean"],
        ):
            subprocess.run([*LEAN, *args], cwd=ROOT / "lean", env=env, check=True)


if __name__ == "__main__":
    main()
