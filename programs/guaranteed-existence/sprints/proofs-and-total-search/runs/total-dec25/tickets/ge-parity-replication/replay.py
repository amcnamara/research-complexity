"""Replay the designated source revision and the separate replication."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


PIN = "9318f471a171c8acfdc23f81676d5007264b76a6"
TREE = "fefabe6410f54916712ea8e20535b9b8a098cdab"
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip())
TARGET = (HERE.parent / "ge-primal-degree").relative_to(ROOT)


def git(*args, data=None):
    return subprocess.check_output(["git", *args], cwd=ROOT, input=data)


def check_files(directory, scripts, modules):
    def run(*args, **opts):
        subprocess.run(args, cwd=ROOT, check=True, **opts)

    run("node", "graph/github_math.cjs", *sorted(directory.glob("*.md")))
    for script in scripts:
        run("python3", "-B", directory / (script + ".py"))
    packages = ROOT.parent / "math/.lake/packages"
    assert git("-C", str(packages / "mathlib"), "rev-parse", "HEAD").decode().strip() == MATHLIB
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(
        str(p) for p in sorted(packages.glob("*/.lake/build/lib/lean"))))
    for name in modules:
        subprocess.run([Path.home() / ".elan/bin/lean", "--trust=0",
                        "-DwarningAsError=true", directory / (name + ".lean")],
                       cwd=ROOT / "lean", env=env, check=True)


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    git("merge-base", "--is-ancestor", PIN, "origin/main")
    target = f"{PIN}:{TARGET}"
    assert git("rev-parse", target).decode().strip() == TREE
    with TemporaryDirectory() as tmp:
        source = Path(tmp)
        for name in git("ls-tree", "--name-only", TREE).decode().splitlines():
            assert Path(name).name == name
            content = git("show", f"{target}/{name}")
            assert git("hash-object", "--stdin", data=content) == git(
                "rev-parse", f"{target}/{name}")
            (source / name).write_bytes(content)
        print("Pinned source", PIN, flush=True)
        check_files(source, ("chains", "forest", "transfer", "mixed"),
                    ("Chain", "Prune", "Charge"))
    print("Separate replication", flush=True)
    check_files(HERE, ("blocks", "adjoint"), ("Placement", "Roots"))


if __name__ == "__main__":
    main()
