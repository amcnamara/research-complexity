"""Replay the scoped CHECK from the original 23-file pin and local review files."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


REV = "4e4dc9ea2a38fb08fa6e0406953ea1787e14030a"
MANIFEST = "7de471955ed6ef3dafc9e680a168b4a841399807d939bb8e75b82ba8a8c61aa6"
HERE = Path(__file__).resolve().parent
RUN = HERE.parent.parent
ROOT = next(d for d in HERE.parents if (d/"harness"/"README.md").is_file())
PARENT = HERE.with_name("ql-vector-retract").relative_to(ROOT)
RECORD = (RUN/"results"/"ql-vector-retract.json").relative_to(ROOT)
THIS = RUN/"results"/"ql-check-retract.json"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def verify(dest):
    entries = [Path(s) for s in git("ls-tree", "-r", "--name-only", REV, "--", str(PARENT))
               .decode().splitlines()] + [RECORD]
    files = {}
    for p in entries:
        raw = git("show", REV+":"+p.as_posix())
        files[p.as_posix()] = hashlib.sha256(raw).hexdigest()
        if p.name in {"retention.py", "schedule.py", "Retention.lean"}:
            (dest/p.name).write_bytes(raw)
    packed = json.dumps(files, sort_keys=True, separators=(",", ":")).encode()
    assert len(files) == 23 and hashlib.sha256(packed).hexdigest() == MANIFEST
    if THIS.exists():
        review = json.loads(THIS.read_bytes())
        pin = review["review"]["pin"]
        assert review["verifies"] == "ql-vector-retract"
        assert pin["revision"] == REV and pin["files"] == files
        print("Published review pin matches", flush=True)
    print("Verified 23 hashes at", REV, flush=True)


def compile_modules(dest):
    packages = ROOT.parent/"math"/".lake"/"packages"
    paths = sorted(packages.glob("*/.lake/build/lib/lean"))
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, [dest, *paths])))
    lean = str(Path.home()/".elan"/"bin"/"lean")
    cwd = ROOT/"lean"
    subprocess.run([lean, "--version"], cwd=cwd, check=True)
    subprocess.run(["git", "-C", str(packages/"mathlib"), "rev-parse", "HEAD"], check=True)
    names = ["Retention", "FiberRank", "Charge", "Independent", "OneAnchor"]
    for name in names:
        src = dest/(name+".lean")
        if name != "Retention":
            src.write_bytes((HERE/src.name).read_bytes())
        cmd = [lean, "-j2", "--trust=0", "-DwarningAsError=true",
               "-R", str(dest), "-o", str(src.with_suffix(".olean")), str(src)]
        subprocess.run(cmd, cwd=cwd, env=env, check=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    with TemporaryDirectory() as tmp:
        isolated = Path(tmp)
        verify(isolated)
        # Exercise only the parent checks used in this review.
        subprocess.run([sys.executable, "-B", "-c",
                        "import retention, schedule; retention.local(); "
                        "retention.tree(); schedule.growth()"], cwd=isolated, check=True)
        for filename in ("families.py", "sizes.py"):
            subprocess.run([sys.executable, "-B", str(HERE/filename)], cwd=isolated, check=True)
        compile_modules(isolated)
