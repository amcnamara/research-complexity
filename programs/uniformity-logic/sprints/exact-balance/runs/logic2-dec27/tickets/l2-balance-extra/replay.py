"""Check the pinned frame deductions and Extra.lean in a scratch build."""
from hashlib import sha256
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os

folder = Path(__file__).resolve().parent
root = folder.parents[7]
pin = "02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a"
dependency = folder.parent.relative_to(root)/"l2-balance-sums"
pins = {
    "Isolation": "8b1c3e85e2654a5e8915908ba95677e7e52c7f4fcf8c44188c0fc37aa59f3521",
    "Frames": "7b99cbd83231631f0eb33c4eb4720c87bc3336f9a3e7c4d806e0b366bc9fb0a8",
}


def prepare(build):
    for name, digest in pins.items():
        path = dependency/(name+".lean")
        raw = run(["git", "show", pin+":"+str(path)], cwd=root, check=True,
                  capture_output=True).stdout
        assert sha256(raw).hexdigest() == digest
        # Reuse the existing proofs of the intermediate lemmas in a new module.
        # Change only visibility in this throwaway copy, preserving every proof.
        lemmas = raw.replace(b"\nprivate lemma ", b"\nlemma ")
        exported = lemmas.replace(b"\nprivate theorem rounded ", b"\ntheorem rounded ")
        (build/(name+".lean")).write_bytes(exported)


def check(build, name):
    search = [build, *(Path.home()/"Workspace/math/.lake/packages").glob(
        "**/.lake/build/lib/lean")]
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, search)))
    lean = Path.home()/".elan/bin/lean"
    source = build if name in pins else folder
    cmd = [lean, "-j1", "-t0", "-DwarningAsError=true", "-R", source,
           "-o", build/(name+".olean"), source/(name+".lean")]
    run(cmd, cwd=root/"lean", env=env, check=True)


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        scratch = Path(temp).resolve()
        prepare(scratch)
        for module in (*pins, "Extra"):
            check(scratch, module)
