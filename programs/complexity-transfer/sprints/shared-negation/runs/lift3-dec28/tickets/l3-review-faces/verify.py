"""Check the two local lemmas against the previously published forcing lemma."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os

here = Path(__file__).resolve().parent
root = next(p for p in here.parents if (p/"GOAL.md").exists())
source = here.parent/"l3-review-formulas"/"Forcing.lean"
release = "10b44afdd74849045cba0f28cce2d7eff4b5438b"
run(["git", "diff", "--exit-code", release, "--", str(source)], cwd=root, check=True)
libs = Path.home()/"Workspace/math/.lake/packages"
with TemporaryDirectory(dir=here) as tmp:
    env = os.environ.copy()
    env["LEAN_PATH"] = os.pathsep.join([tmp]+[str(p) for p in libs.glob("*/.lake/build/lib/lean")])

    def lean(*args):
        run([str(Path.home()/".elan/bin/lean"), "-j2", "--trust=0", "-DwarningAsError=true",
             *args], cwd=root/"lean", env=env, check=True)

    lean("-R", source.parent, "-o", Path(tmp)/"Forcing.olean", source)
    lean(here/"History.lean")
    lean(here/"Component.lean")
