"""Recheck this replication and just the two pinned arguments with their companions."""

import json
import os
from pathlib import Path
import re
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "research" / "README.md").is_file())
PIN = "862fa2450a5757a409f13fe3e07500c0e1ce6c72"
TREE = "1ef7e22681f3b46d35032751d6824d354e84934f"
ASSIGNED = HERE.with_name("ge-surplus-degree").relative_to(ROOT)
BLOBS = {
    "width.md": "0d3b6e946d466788d51e612a7dffd055d2ad8938",
    "padding.md": "9e9f350228df1bfff9e5995b76a454b1d48d3bd6",
    "width.py": "6f91989e41c182a46c4ecdf565e1143bcc1416ba",
    "padding.py": "cffb3b580c6f8e373684dbe0864a943904671d33",
    "Degree.lean": "2b51504c4bd6919e0b045bc4719edaedc5de1d51",
    "Padding.lean": "64697168f4ad813439750eb71c75705b56e18570",
}
FIRST = "e687fe5e2549db5823d9114cb135c691ede57748"
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def git(*args, data=None):
    return check_output(["git", *args], cwd=ROOT, input=data)


def check_sources(out):
    assert git("rev-parse", f"{PIN}:{ASSIGNED}").decode().strip() == TREE
    record = json.loads(git("show", f"{PIN}:{ASSIGNED.parents[1]}/results/ge-surplus-degree.json"))
    for name, blob in BLOBS.items():
        path = ASSIGNED / name
        assert str(path) in record["evidence"]
        data = git("show", f"{PIN}:{path}")
        assert git("hash-object", "--stdin", data=data).decode().strip() == blob
        (out / name).write_bytes(data)
    for name in ("freeze.md", "derivation.md", "masks.py"):
        path = (HERE / name).relative_to(ROOT)
        assert (HERE / name).read_bytes() == git("show", f"{FIRST}:{path}")
    print("Pinned proof sources and pre-comparison material match.", flush=True)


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
            assert set(axioms.split(", ")) <= {"propext", "Classical.choice", "Quot.sound"}
            count += 1
    assert count == expected, (count, expected)


def main():
    if not __debug__ or os.getenv("PYTHONOPTIMIZE"):
        raise RuntimeError("Python assertions must be enabled")
    with TemporaryDirectory() as directory:
        pin = Path(directory)
        check_sources(pin)
        docs = sorted(HERE.glob("*.md")) + [pin / "width.md", pin / "padding.md"]
        run(["node", "graph/github_math.cjs", *docs], cwd=ROOT, check=True)
        for script in (HERE / "masks.py", pin / "width.py", pin / "padding.py"):
            run([sys.executable, "-B", script], cwd=script.parent, check=True)
        for folder, modules, count in (
            (HERE, ("Exact", "Square", "Count", "Threshold"), 18),
            (pin, ("Degree", "Padding"), 5),
        ):
            with TemporaryDirectory() as build:
                check_lean(folder, modules, Path(build), count)
    print("Both replays passed.")


if __name__ == "__main__":
    main()
