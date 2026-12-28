"""Rebuild Join.lean against the immutable upper proof from the checkout root."""
import hashlib
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


PIN = "615dc3f65c31f136b546d0de2c35478eb8c6768d"
HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(
    ["git", "-C", HERE, "rev-parse", "--show-toplevel"], text=True).strip())
PARENT = HERE.with_name("sb-anchor-price").relative_to(ROOT)
FILES = {
    "Cuts.lean": "0f7e2c9720052a6a1948552cab98daa128c75f5e88b692a74bea7b9d3384aaa8",
    "Reader.lean": "70838377c58b583b5f72b2e0246876125cbe963f36625992d85c9f9d3550669d",
    "Rows.lean": "542d256a63378e0badfa627581389bdde6958d5d98176c07fb4c7b7154d837fe",
    "prices.md": "48f4ae77583b15e2fc2ba6af55654eacbc0fa196e4216ba34b7b72fbcbaa423b",
    "proof.md": "499a8cd5a46e0a33e33125323f83a0242409ad164595f9c77b56e5ca6b076530",
    "replay.py": "3ee7a3ba12fa6de1633c9c877cad67ca2ae96e93ef135d167afbfacbb2472a4b",
    "verify.sh": "8bf55af7b6f718ec59292a65cdfe2637f500885677a02795db044d5976aeb275"
}


def unpack(work):
    for name, expected in FILES.items():
        data = subprocess.check_output(["git", "show", f"{PIN}:{PARENT / name}"], cwd=ROOT)
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(name)
        (work / name).write_bytes(data)
    print("Verified all seven pinned files", flush=True)


def rebuild(work):
    packages = Path(os.environ.get("MATH_PACKAGES", Path.home() / "Workspace/math/.lake/packages")).resolve()
    revision = subprocess.check_output(
        ["git", "-C", packages / "mathlib", "rev-parse", "HEAD"], text=True).strip()
    if revision != "c44e0c8ee63ca166450922a373c7409c5d26b00b":
        raise ValueError(revision)
    lean = Path.home() / ".elan/bin/lean"
    version = (ROOT / "lean/lean-toolchain").read_text().strip()
    libs = sorted(packages.glob("**/.lake/build/lib/lean"))
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, [work, *libs])))
    (work / "Join.lean").write_bytes((HERE / "Join.lean").read_bytes())
    for unit in ("Rows", "Cuts", "Reader", "Join"):
        subprocess.run([lean, "+" + version, "-j", "2", "--trust=0",
                        "-DwarningAsError=true", "-o", unit + ".olean", unit + ".lean"],
                       cwd=work, env=env, check=True)


if __name__ == "__main__":
    with TemporaryDirectory(prefix="scale-review-") as directory:
        dest = Path(directory)
        unpack(dest)
        subprocess.run(["python3", "-B", "-c",
                        "import replay as r; r.row_checks(); r.cut_checks(); "
                        "r.wrong_table(); r.overlap_checks(); r.costs()"], cwd=dest, check=True)
        rebuild(dest)
