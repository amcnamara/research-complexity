"""Run from the repository root with Python 3.10+ and Lean 4.19.0.

Only the pinned selector construction, the three tests and three Lean files
of the imported ordering estimate, and the present checks are executed.
"""
from hashlib import sha256
import os
from pathlib import Path
import subprocess as sp
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
PIN = "3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5"
PARENT = "programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25"
DIGESTS = {
    "Restriction.lean": "d4a7a9d284d9c4f97b291e7af2d5b8ed39896ead3a20a3d79e81a36556339702",
    "Tensor.lean": "11f3d813046f70692e0435bdbdaf5299a8ff1aa1133b232a9afe956343379218",
    "checks.md": "4004f7e5fe30d9a8a6ab9d9a56544aee6041cf901db055449412a4c8131df783",
    "choices.md": "00ae7803f8406119fa799d56f08cafd2295f8733b4b5a20b0805f6f231444f67",
    "gates.md": "baef87fa83cf5dd6099b2d4960b8d958b96d2e4fd85f7fb174ab8cd213648921",
    "priority.md": "69dec1bf93b641fd0c117d9c86c15792cbc9a3c18501720ec9b6796bd93a83e7",
    "priority.py": "907fdea6310566b665c9ac0e74b3763ec9ddfc7766d06e318e03ba0a18997f65",
    "replay.py": "aec23789c0d68092ce76c54b8daf81b9ef54d4f3e528a47937c31d97429ecafa",
    "selector.md": "134cd03ccc894a1033b03e011aa18e3d3517a974fe031f52944020a5af035b24",
    "transfer.md": "a89e872c7a0182bf14965085b398d3ff0fb993ede74779b7337b8e19624b6e7a",
    "neg-share-proof.json": "f2f609dc8b36b160bfc4d76796c89216c35c9047718f1628908c5770a8378190"
}
ORDER = "499b4c7c01a23efe920cc08283def77f3d4a9c78"
SOURCE = "programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven"
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def read(rev, path):
    return sp.check_output(["git", "show", rev+":"+path])


def verify_pin():
    for name, digest in DIGESTS.items():
        folder = "results" if name.endswith(".json") else "tickets/neg-share-proof"
        data = read(PIN, f"{PARENT}/{folder}/{name}")
        assert sha256(data).hexdigest() == digest, name
    print("parent digests", len(DIGESTS), flush=True)


def lean(tmp):
    project = Path(os.environ.get("MATHLIB_PROJECT", "../math")).resolve()
    env = dict(os.environ)
    env["PATH"] = str(Path.home()/".elan/bin")+os.pathsep+env["PATH"]
    env.pop("LEAN_PATH", None)

    def out(*cmd):
        return sp.check_output(cmd, cwd=project, env=env, text=True).strip()

    lib = ".lake/packages/mathlib"
    assert out("git", "-C", lib, "rev-parse", "HEAD") == MATHLIB
    assert not out("git", "-C", lib, "status", "--porcelain", "--untracked-files=no")
    paths = out("lake", "env", "printenv", "LEAN_PATH").split(os.pathsep)
    env["LEAN_PATH"] = os.pathsep.join(p for p in paths if p and
                                      (project/p).resolve() != project/".lake/build/lib/lean")
    version = out("lean", "--version")
    assert "version 4.19.0," in version
    print(version, flush=True)
    for name in ("Choice", "Matching", "Signed", "Cost", "Placement", "Split"):
        path = HERE/(name+".lean")
        if name in ("Cost", "Placement", "Split"):
            path = tmp/path.name
            path.write_bytes(read(ORDER, SOURCE+"/"+path.name))
        print("checking",path.name,flush=True)
        sp.run(["lean","--trust=0","-DwarningAsError=true","-j","3",
                "--root="+str(path.parent), str(path)], cwd=project, env=env, check=True)


def run():
    verify_pin()
    for test in ("gates", "lists"):
        sp.run([sys.executable, "-B", str(HERE/(test+".py"))], check=True)
    with TemporaryDirectory() as folder:
        tmp = Path(folder)
        for test in ("verify", "records", "sampling"):
            path = tmp/(test+".py")
            path.write_bytes(read(ORDER, SOURCE+"/"+path.name))
            sp.run([sys.executable, "-B", str(path)], cwd=tmp, check=True)
        lean(tmp)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run()
