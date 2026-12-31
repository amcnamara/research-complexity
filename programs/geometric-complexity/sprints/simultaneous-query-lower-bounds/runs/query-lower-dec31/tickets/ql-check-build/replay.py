"""Run from the repo root with the pinned Lean and the sibling Mathlib build."""

import hashlib
import json
import os
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory

ROOT = Path.cwd()
HERE = Path(__file__).resolve().parent
RUN = HERE.parents[1].relative_to(ROOT)
PIN = "2ad94bc4d09a8f32109e64b5075b42851581e685"
MODULES = ("Layers", "Characters", "Tags", "Density", "Recovery", "Dictionary", "Minor", "AllSigns")


def pinned(path):
    return check_output(["git", "show", f"{PIN}:{path}"])


def replay(folder):
    result = str(RUN / "results/ql-build.json")
    data = {result: pinned(result)}
    for path in json.loads(data[result])["evidence"]:
        data[path] = pinned(path)
    if len(data) != 15:
        raise ValueError("Incomplete parent")
    # The harness creates this manifest at handback.
    manifest = RUN / "results/ql-check-build.json"
    if manifest.is_file():
        review = json.loads(manifest.read_text())["review"]["pin"]
        hashes = {p: hashlib.sha256(v).hexdigest() for p, v in data.items()}
        if review["revision"] != PIN or review["files"] != hashes:
            raise ValueError("Parent pin mismatch")
        print("15 parent hashes verified", flush=True)
    for name in MODULES:
        file = name + ".lean"
        (folder / file).write_bytes(data[str(RUN / "tickets/ql-build" / file)])

    packages = ROOT.parent / "math/.lake/packages"
    paths = [folder, *sorted(packages.glob("*/.lake/build/lib/lean"))]
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, paths)))
    lean = Path.home() / ".elan/bin/lean"
    run([lean, "--version"], cwd=ROOT / "lean", check=True)
    for name in (*MODULES, "TraceCheck", "SharedGrid"):
        source = folder if name in MODULES else HERE
        run(
            [
                lean,
                "-j2",
                "--trust=0",
                "-DwarningAsError=true",
                "-R",
                source,
                "-o",
                folder / (name + ".olean"),
                source / (name + ".lean"),
            ],
            cwd=ROOT / "lean",
            env=env,
            check=True,
        )


if __name__ == "__main__":
    run([sys.executable, "-B", HERE / "stress.py"], check=True)
    with TemporaryDirectory() as build:
        replay(Path(build))
