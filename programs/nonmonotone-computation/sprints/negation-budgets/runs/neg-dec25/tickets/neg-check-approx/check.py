"""Replay from the repository root. Only the assigned approximation comparison.

Python 3.10+, Lean 4.19.0, and a built Mathlib environment are needed.
Set MATHLIB_PROJECT to select the environment (default ../math).
"""
from hashlib import sha256
import os
from pathlib import Path
import runpy
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SOURCE = "ff4c10ef61be9061fe3755c5c7d41008264ddc27:programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/"
MATCHING = "0b4b530e89a03264404a378fbfb585751fde1b1d:programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-tournament/"
DIGESTS = {
    "Correction.lean": "6f8be911de62ad0882900c40656b7187247d994498dd2471b515e24b6d8a757f",
    "Filter.lean": "bbfd686417f20aee59804f03cac0c69645bc910128b3dc1813a9e734eb929bb2",
    "Price.lean": "6989289e5b343a7b741444bc385cdc8256c7fa1721bbadb3be01d2dd6f79ab8f",
    "blocks.md": "59e2ce113f1188fda818a57c4c9a72b68091613a8de1a0445a7428dcf8f62705",
    "bounds.md": "407d0f968ddd1f678c16e202b44a8c4a363e0a21e8924fbb5b696fceed3d3e4b",
    "repair.md": "f00805db22c8326dc70a5d13f81501c7c3febf0b6f236857c3e804c032c8aef6",
    "repair.py": "94ac1a8ea04256141166793c4891accf85b1a7435764aa5882a0517d929d49fe",
    "result.md": "3554c54522fbc822fe431148c17628e5f97b98f59da657da1d9834dac3a6906c",
    "sampling.md": "780b172b7a08e587a5a2244b54bcae7ebb61cf1789717744669b5eef7d7a1771",
    "sampling.py": "90c3773fcb249589e11f9a0d4573f6c866c18ece34b0883cfcbe66069a50689c",
    "tolerance.md": "aa6351e75d0f299313de9d4c2dbac5c3c44ec6db3118a9d3251dc2286919a9c7",
    "updated.md": "a1db6e2a190858d47a358e96a6dc319fa2342df5f15617355e14e4953a1b2343"
}
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def checkout(tmp):
    for name, digest in DIGESTS.items():
        data = sp.check_output(["git", "show", SOURCE+name])
        assert sha256(data).hexdigest() == digest, name
        if name.endswith((".lean", ".py")):
            (tmp/name).write_bytes(data)
    print("parent digests",len(DIGESTS),flush=True)
    for name in ("Matching.lean", "Signed.lean"):
        (tmp/name).write_bytes(sp.check_output(["git", "show", MATCHING+name]))


def lean(tmp):
    env = dict(os.environ)
    env["PATH"] = str(Path.home()/".elan/bin")+os.pathsep+env["PATH"]
    env.pop("LEAN_PATH",None)
    project = Path(env.get("MATHLIB_PROJECT","../math")).resolve()

    def out(*cmd):
        return sp.check_output(cmd,cwd=project,env=env,text=True).strip()

    lib = ".lake/packages/mathlib"
    assert out("git","-C",lib,"rev-parse","HEAD")==MATHLIB
    assert not out("git","-C",lib,"status","--porcelain","--untracked-files=no")
    paths = out("lake","env","printenv","LEAN_PATH").split(os.pathsep)
    env["LEAN_PATH"] = os.pathsep.join(p for p in paths if p and
                                      (project/p).resolve() != project/".lake/build/lib/lean")
    version = out("lean","--version")
    assert "version 4.19.0," in version
    print(version,flush=True)
    for folder, names in [(HERE,("Loss","Series","Gaps","Views","Budget")),
                          (tmp,("Price","Correction","Filter","Matching","Signed"))]:
        for name in names:
            print("checking",name,flush=True)
            sp.run(["lean","--trust=0","-DwarningAsError=true","-j","3",
                    "--root="+str(folder), str(folder/(name+".lean"))],
                   cwd=project,env=env,check=True)


def main():
    with TemporaryDirectory() as d:
        tmp = Path(d)
        checkout(tmp)
        for script in ("edges.py","prefix.py"):
            sp.run([sys.executable,"-B",str(HERE/script)],check=True)
        sampling = runpy.run_path(str(tmp/"sampling.py"))
        sampling["ratios"]()
        sampling["interpolation"]()
        sys.stdout.flush()
        sp.run([sys.executable,"-B",str(tmp/"repair.py")],cwd=tmp,check=True)
        lean(tmp)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
