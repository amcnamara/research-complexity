"""Check the payment lemmas at trust zero against the published support lemma."""

import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[7]
PIN = "b06dbf1d402c0817d773292ae297a2c8bd2871e0"
SOURCE = "programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-active-control/Active.lean"


def check():
    with TemporaryDirectory(dir=HERE) as cache:
        tmp = Path(cache)
        source = tmp / "Active.lean"
        source.write_bytes(subprocess.check_output(["git", "show", PIN + ":" + SOURCE], cwd=ROOT))
        libs = sorted((ROOT.parent / "math/.lake/packages").glob("*/.lake/build/lib/lean"))
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, [tmp, *libs])))
        cmd = [str(Path.home() / ".elan/bin/lean"), "-j2", "--trust=0", "-DwarningAsError=true"]
        for path, flags in [(source, ["-o", str(tmp / "Active.olean")]),
                            (HERE / "Selection.lean", []), (HERE / "Payment.lean", [])]:
            subprocess.run(cmd + ["--root=" + str(path.parent), *flags, str(path)],
                           env=env, cwd=ROOT / "lean", check=True)


if __name__ == "__main__":
    check()
