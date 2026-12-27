"""Recheck the local declarations and the earlier disjunct bound with Lean."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def main():
    ticket = Path(__file__).resolve().parent
    prior = ticket.parent / "tape-window-switch"
    lean = shutil.which("lean") or Path.home() / ".elan/bin/lean"
    packages = Path(os.environ["MATHLIB_PACKAGES"])
    with tempfile.TemporaryDirectory(dir=ticket) as obj:
        paths = [obj, *map(str, packages.resolve().glob("*/.lake/build/lib/lean"))]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))

        def check(*args):
            subprocess.run([lean, "-j", "2", "-t", "0", "-DwarningAsError=true", *args],
                           cwd="lean", env=env, check=True)

        check("-R", prior, "-o", Path(obj) / "Bounds.olean", prior / "Bounds.lean")
        check(ticket / "Clock.lean")


if __name__ == "__main__":
    main()
