"""Check the Lean lemmas, importing Balance only from the cited revision."""

import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
COMMIT = "63a628c70a2191dfb0e2fe5401892b8008969d59"
BALANCE = "programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extensional-tags/Balance.lean"


def main():
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"],
                                       cwd=HERE, text=True).strip())
    packages = Path(os.getenv("PACKAGES", Path.home()/"Workspace/math/.lake/packages"))
    lean = os.getenv("LEAN", str(Path.home()/".elan/bin/lean"))
    with tempfile.TemporaryDirectory() as work:
        out = Path(work)
        prior = subprocess.check_output(["git", "show", COMMIT + ":" + BALANCE], cwd=root)
        (out/"Balance.lean").write_bytes(prior)
        paths = [work] + [str(p.resolve()) for p in sorted(packages.glob("*/.lake/build/lib/lean"))]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))

        def check(*args):
            subprocess.run([lean, "--trust=0", "-DwarningAsError=true", *args],
                           cwd=root/"lean", env=env, check=True)

        check("--version")
        check("--root="+work, "-o", out/"Balance.olean", out/"Balance.lean")
        for file in ("Probes.lean", "Apply.lean", "Batch.lean"):
            check(HERE/file)


if __name__ == "__main__":
    main()
