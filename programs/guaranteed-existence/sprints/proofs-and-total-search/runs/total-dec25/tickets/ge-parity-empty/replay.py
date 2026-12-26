"""Recheck this replication and just the pinned support argument with its companions."""

import json
import os
from pathlib import Path
import re
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "research" / "README.md").is_file())
PIN = "8efb2165427260a5199ea0a8a669903801bc1ce9"
TREE = "b6fbf20d504fc0ce967eac0d2cb816a39489bc92"
ASSIGNED = HERE.with_name("ge-surplus-unrestricted").relative_to(ROOT)
BLOBS = {
    "restriction.md": "8550b69e8a8f793c5c17c140c61d1489734de296",
    "restriction.py": "7e1d7042a1e20e608da9c594bd5c3569ba4366c4",
    "Matching.lean": "7cf50a637547a7cd647bdee4b16e26533d8d5503",
}
FIRST = "4e23661b9168da55a3589542378cfc617f85164b"
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def git(*args, data=None):
    return check_output(["git", *args], cwd=ROOT, input=data)


def check_sources(out):
    assert git("rev-parse", f"{PIN}:{ASSIGNED}").decode().strip() == TREE
    record = json.loads(git("show", f"{PIN}:{ASSIGNED.parents[1]}/results/ge-surplus-unrestricted.json"))
    for name, blob in BLOBS.items():
        path = ASSIGNED / name
        assert str(path) in record["evidence"]
        data = git("show", f"{PIN}:{path}")
        assert git("hash-object", "--stdin", data=data).decode().strip() == blob
        (out / name).write_bytes(data)
    for name in ("freeze.md", "independent.md", "adverse.py"):
        path = (HERE / name).relative_to(ROOT)
        assert (HERE / name).read_bytes() == git("show", f"{FIRST}:{path}")
    # One final blank line was removed for the repository whitespace check.
    draft = (HERE / "local.py").read_bytes() + b"\n"
    assert git("hash-object", "--stdin", data=draft).decode().strip() == (
        "9b68c65cda395888ca6e42714df5185bd356b80b"
    )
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
        docs = sorted(HERE.glob("*.md")) + [pin / "restriction.md"]
        run(["node", "graph/github_math.cjs", *docs], cwd=ROOT, check=True)
        for script in (HERE / "adverse.py", HERE / "local.py", pin / "restriction.py"):
            run([sys.executable, "-B", script], cwd=script.parent, check=True)
        for folder, modules, count in (
            (HERE, ("Greedy", "Local", "Cubes", "Graph", "Rank"), 12),
            (pin, ("Matching",), 2),
        ):
            with TemporaryDirectory() as build:
                check_lean(folder, modules, Path(build), count)
    print("Both replays passed.")


if __name__ == "__main__":
    main()
