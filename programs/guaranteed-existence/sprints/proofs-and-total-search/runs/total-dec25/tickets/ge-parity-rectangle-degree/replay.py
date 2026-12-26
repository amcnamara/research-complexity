"""Replay the frozen derivation, the exact pin comparison and both Lean files."""

import os
from pathlib import Path
import re
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "research" / "README.md").is_file())
PIN = "72d60e643b30a47e719a36622f4df64427c180ee"
TREE = "c2fe8aadb7749ecbef814c3a1be1d0f2b2e5531e"
TARGET = HERE.with_name("ge-order-rectangles").relative_to(ROOT)
BLOBS = {
    "degree.md": "dec368516f4f99384c5c83d36e8ed46d8eebe9f6",
    "matching.md": "0311aa9e668c53d5962dddff6cfbe985e41ebfa1",
}
FIRST = "14590c8342504b7ee1ac2ccf5f7bdab340196f1c"
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def git(*args, data=None):
    return check_output(["git", *args], cwd=ROOT, input=data)


def check_sources(out):
    assert git("rev-parse", f"{PIN}:{TARGET}").decode().strip() == TREE
    for name, blob in BLOBS.items():
        data = git("show", f"{PIN}:{TARGET / name}")
        assert git("hash-object", "--stdin", data=data).decode().strip() == blob
        (out / name).write_bytes(data)
    for name in ("freeze.md", "independent.md", "check.py"):
        path = (HERE / name).relative_to(ROOT)
        assert (HERE / name).read_bytes() == git("show", f"{FIRST}:{path}")
    low = (HERE / "Low.lean").read_bytes()
    assert git("hash-object", "--stdin", data=low).decode().strip() == (
        "02241844bff12913c89ada8c6feec6085b6cbc6a"
    )
    print("Pinned source, model and pre-comparison material match.", flush=True)


def check_lean(folder, modules, build, expected):
    packages = ROOT.parent / "math" / ".lake" / "packages"
    assert git("-C", str(packages / "mathlib"), "rev-parse", "HEAD").decode().strip() == MATHLIB
    libs = [str(p) for p in sorted(packages.glob("*/.lake/build/lib/lean"))]
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(libs + [str(build)]))
    lean = Path.home() / ".elan" / "bin" / "lean"
    cwd = ROOT / "lean"
    version = check_output([lean, "--version"], cwd=cwd, env=env, text=True)
    assert "version 4.19.0" in version, version
    count = 0
    for module in modules:
        output = check_output([
            lean, "--trust=0", "-DwarningAsError=true", f"--root={folder}",
            "-o", build / (module + ".olean"), folder / (module + ".lean")
        ], cwd=cwd, env=env, text=True)
        print(output, end="", flush=True)
        for axioms in re.findall(r"depends on axioms: \[([^\]]+)\]", output):
            assert set(re.split(r",\s*", axioms)) <= {"propext", "Classical.choice", "Quot.sound"}
            count += 1
    assert count == expected, (count, expected)


def main():
    if not __debug__ or os.getenv("PYTHONOPTIMIZE"):
        raise RuntimeError("Python assertions must be enabled")
    with TemporaryDirectory() as directory:
        out = Path(directory)
        check_sources(out)
        docs = sorted(HERE.glob("*.md")) + [out / "degree.md"]
        run(["node", "graph/github_math.cjs", *docs], cwd=ROOT, check=True)
        for script in ("check.py", "controls.py"):
            run([sys.executable, "-B", script], cwd=HERE, check=True)
        check_lean(HERE, ("Low", "High"), out, 9)
    print("All checks passed.")


if __name__ == "__main__":
    main()
