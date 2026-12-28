"""Replay the fixed-count checks with source files from the immutable review pin."""
import hashlib
import itertools
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from exact import compare


HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(
    ["git", "-C", HERE, "rev-parse", "--show-toplevel"], text=True).strip())
PARENT = HERE.with_name("sb-many-receivers").relative_to(ROOT)
REV = "a45e80db1d83e5301de6c5d34b55389c5f06ae89"
FILES = {
    "Log.lean": "490127e90e9b424a1d530e1539f1195311d3886305df21bd3a97370b9456d145",
    "Sparse.lean": "510734b925fd0fe73960161288b79df406475975c287c5cbc88bbd6ad81d087d",
    "controls.py": "b85692204dddb403599482e278b737cee70b1d9bfe28c774e13875d8271e2603",
    "fourth.py": "04693787b03c3d5c3fc0422f64dae3eb587707d4721863565d20b65beb0a3fb2",
    "moments.py": "c5cade62ac7bbe9e8fe13fda4e0ad3c3a9c7453b39a2fc7347c47bf39ece4895"
}


def read_sources(work):
    for name, expected in FILES.items():
        source = subprocess.check_output(["git", "show", f"{REV}:{PARENT / name}"], cwd=ROOT)
        if hashlib.sha256(source).hexdigest() != expected:
            raise ValueError(name)
        (work / name).write_bytes(source)


def check_counts(work):
    for name in ("moments.py", "fourth.py"):
        subprocess.run([sys.executable, "-B", work / name], cwd=work, check=True)
    sys.path.insert(0, str(work))
    from controls import table, fixed

    tab = table(8, 4)
    for receivers in (6, 9, 13):
        cases = 0
        for sizes in itertools.combinations_with_replacement(range(4, 8), receivers):
            actual, redraw = fixed(8, 4, sizes, tab)
            if actual < redraw or (actual, redraw) != compare(8, 4, sizes):
                raise ArithmeticError(sizes)
            cases += 1
        print(receivers, "receivers, exact agreement of both probabilities in", cases, "cases", flush=True)


def check_lean(work):
    packages = Path(os.environ.get("MATH_PACKAGES", Path.home() / "Workspace/math/.lake/packages")).resolve()
    mathlib = subprocess.check_output(["git", "-C", packages / "mathlib", "rev-parse", "HEAD"], text=True).strip()
    if mathlib != "c44e0c8ee63ca166450922a373c7409c5d26b00b":
        raise ValueError(mathlib)
    version = (ROOT / "lean/lean-toolchain").read_text().strip()
    libs = sorted(packages.glob("**/.lake/build/lib/lean"))
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, libs)))
    for name in ("Log.lean", "Sparse.lean"):
        subprocess.run([Path.home() / ".elan/bin/lean", "+" + version, "-j", "2",
                        "--trust=0", "-DwarningAsError=true", name], cwd=work, env=env, check=True)


if __name__ == "__main__":
    with TemporaryDirectory(prefix="counts-review-") as directory:
        dest = Path(directory)
        read_sources(dest)
        check_counts(dest)
        check_lean(dest)
