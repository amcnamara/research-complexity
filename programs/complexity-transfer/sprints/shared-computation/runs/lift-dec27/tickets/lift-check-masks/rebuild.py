"""Build just the pinned mask proof dependencies and the two review modules."""
from hashlib import sha256
import os
from pathlib import Path
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
REV = "55fb30d1931791936b93a5bb50ffe35de5e3cae6"
PARENT = "programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-masks"
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
MODULES = {
    "Costs": "eb3bd6f1e29908b731f13a823c0061ee6f23b2aadb66fcfe78decafecba8ac0c",
    "Mass": "42bda47410c73ca172426dc8b3118ce23be6308a06d0dff61e0ce4ad92b26d94",
    "Cubes": "ef781d71852a83ce24636ee7ae3fbdcd87cb6be5e71efa3a07405528b63a6ff6",
    "Weighted": "0d885bb32c45b22bdff935e5e3180685dc205ec6ea73829cfa66f493bd3ec6d9",
    "Mode": "337eda636f721f1e537f7aeb48f3168aff215ae6e160219ad86b8847a4bb4740",
    "Layer": "cddec13077a0cf51b02cc97976ff87c150f3826ba7ca8078dbe478751392eb77",
    "Cover": "812088be46ca0dad2feef979f3a71b5171b11009643614de0656ec8db95ae2f8",
}


def check(workspace):
    env = os.environ.copy()
    env.pop("LEAN_PATH", None)
    env["PATH"] = str(Path.home()/".elan/bin") + os.pathsep + env["PATH"]

    def output(*args):
        return sp.check_output(args, cwd=workspace, env=env, text=True).strip()

    mathlib = workspace/".lake/packages/mathlib"
    if (output("git", "-C", mathlib, "rev-parse", "HEAD") != MATHLIB
            or output("git", "-C", mathlib, "status", "--porcelain", "--untracked-files=no")):
        raise SystemExit("Expected clean pinned Mathlib")
    version = output("lean", "--version")
    print(version, flush=True)
    if "version 4.19.0," not in version:
        raise SystemExit("Unexpected toolchain")
    deps = [p for p in output("lake", "env", "printenv", "LEAN_PATH").split(os.pathsep)
            if p and (workspace/p).resolve() != workspace/".lake/build/lib/lean"]
    with TemporaryDirectory() as tmp:
        temp = Path(tmp)
        env["LEAN_PATH"] = os.pathsep.join([tmp, *deps])
        for name, digest in MODULES.items():
            path = f"{REV}:{PARENT}/{name}.lean"
            data = sp.check_output(["git", "show", path], cwd=HERE)
            if sha256(data).hexdigest() != digest:
                raise SystemExit("Wrong source " + path)
            (temp/(name+".lean")).write_bytes(data)
        for name in [*MODULES, "LogCost", "Bounds"]:
            src = temp if name in MODULES else HERE
            print(name, flush=True)
            cmd = ["lean", "--trust=0", "-j", "3", "-DwarningAsError=true",
                   "--root="+str(src), "-o", str(temp/(name+".olean")), str(src/(name+".lean"))]
            result = sp.run(cmd, env=env, cwd=workspace, stdout=sp.PIPE, text=True)
            print(result.stdout, end="", flush=True)
            result.check_returncode()
            if "sorryAx" in result.stdout:
                raise SystemExit("Incomplete declaration")
        print("Checked both review modules on pinned dependencies")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Pass the sibling Mathlib workspace")
    check(Path(sys.argv[1]).resolve())
