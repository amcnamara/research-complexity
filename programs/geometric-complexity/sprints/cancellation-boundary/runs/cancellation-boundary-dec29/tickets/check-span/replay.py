"""Replay the scoped parent checks at the review pin and the independent tests.

Run from the checkout root with its lean toolchain and sibling math workspace.
The temporary directory keeps the original two Python modules together.
"""

import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


PIN = "916648f8b8f3453f86e3ccb472c5aa48aba4cde7"


def main():
    root = Path.cwd()
    here = Path(__file__).resolve().parent
    parent = here.relative_to(root).parent / "aggregate-ports"
    libs = sorted((root.parent / "math/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, libs)))

    def check(path):
        print(path.name, flush=True)
        if path.suffix == ".py":
            subprocess.run([sys.executable, "-B", path], check=True)
        else:
            subprocess.run([Path.home()/".elan/bin/lean", "-j2", "--trust=0",
                            "-DwarningAsError=true", "--stdin"], input=path.read_bytes(),
                           cwd=root/"lean", env=env, check=True)

    with TemporaryDirectory(dir=here) as tmp:
        for name in ("paired.py", "span.py", "Paired.lean", "Span.lean"):
            src = subprocess.check_output(["git", "show", f"{PIN}:{parent/name}"])
            file = Path(tmp)/name
            file.write_bytes(src)
            check(file)
    for name in ("contrast.py", "Charge.lean", "Readout.lean", "Rows.lean"):
        check(here/name)


if __name__ == "__main__":
    main()
