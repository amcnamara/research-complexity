"""Rebuild the four-view module in temporary storage and check the Lean files."""

import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def main():
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"],
                                       cwd=HERE, text=True).strip())
    packages = Path(os.getenv("PACKAGES", Path.home()/"Workspace/math/.lake/packages"))
    lean = os.getenv("LEAN", str(Path.home()/".elan/bin/lean"))
    with tempfile.TemporaryDirectory() as work:
        paths = [work] + [str(p.resolve()) for p in sorted(packages.glob("*/.lake/build/lib/lean"))]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))

        def check(*args):
            subprocess.run([lean, "--trust=0", "-DwarningAsError=true", *args],
                           cwd=root/"lean", env=env, check=True)

        check("--version")
        check("--root="+str(HERE), "-o", Path(work)/"Views.olean", HERE/"Views.lean")
        check(HERE/"Pair.lean")
        check(HERE/"Terminal.lean")


if __name__ == "__main__":
    main()
