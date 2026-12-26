"""Run from this checkout with Python 3.12+ and the project Lean toolchain."""

from os import environ
from pathlib import Path
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory


def replay():
    here = Path(__file__).resolve().parent
    root = next(p for p in here.parents if (p / "lean" / "lean-toolchain").is_file())
    lean = Path.home() / ".elan" / "bin" / "lean"
    with TemporaryDirectory() as out:
        def proof(file, *args):
            run([lean if lean.is_file() else "lean", "--trust=0", "-DwarningAsError=true",
                 f"--root={here}", *args, here / file],
                cwd=root / "lean", env=dict(environ, LEAN_PATH=out), check=True)

        proof("Pivots.lean", "-o", Path(out) / "Pivots.olean")
        proof("Incidence.lean")
        proof("Corners.lean")
    for file in ("check.py", "squares.py", "directions.py"):
        run([executable, "-B", here / file], check=True)


if __name__ == "__main__":
    replay()
