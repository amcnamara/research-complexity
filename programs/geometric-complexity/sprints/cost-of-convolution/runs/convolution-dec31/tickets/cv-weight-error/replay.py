"""Run the finite lemmas without writing build products to the checkout."""

import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[7]


def main():
    lean = [str(Path.home() / ".elan/bin/lean"), "-j2", "--trust=0",
            "-DwarningAsError=true", f"--root={HERE}"]
    paths = [str(p) for p in (ROOT.parent / "math/.lake/packages").glob("*/.lake/build/lib/lean")]
    with TemporaryDirectory() as tmp:
        env = dict(os.environ, LEAN_PATH=os.pathsep.join([tmp] + paths))
        for name in ("Threshold", "Overlap", "Polygon"):
            command = lean + ["-o", str(Path(tmp) / (name + ".olean")), str(HERE / (name + ".lean"))]
            subprocess.run(command, cwd=ROOT / "lean", env=env, check=True)


if __name__ == "__main__":
    main()
