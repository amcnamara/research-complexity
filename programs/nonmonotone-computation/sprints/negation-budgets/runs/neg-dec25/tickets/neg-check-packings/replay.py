"""Recheck the approved finite lemmas with the checkout's Lean 4.19.0."""

import argparse
from hashlib import sha256
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
import os
import sys

HERE = Path(__file__).resolve().parent
REV = "9534a85d2038bda605f03e82ecfe7a342c7d805b"
PARENT = "programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced"
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
DIGESTS = {
    "Shears.lean": "b8e79acb0af004a80715679c21ec542a301c0602810662d6d5e7eb99d2961246",
    "Weights.lean": "8e64ff8423101e337453b25892fd7bd95d3f2eaf98d18932dd0d5f0230157ada",
    "words.py": "12b85bab02c897b4bdab3332ae7ca2501c6059959616573a67112c0c7afba1c0",
}
# Both changes are inside proofs. Never edit the parent's files.
COMPAT = {
    "Shears.lean": ("  linarith\n\n#print axioms escape",
                    "  dsimp only at hh\n  linarith\n\n#print axioms escape"),
    "Weights.lean": ("notMem_range_self (sub h)", "Nat.lt_irrefl _ (mem_range.mp (sub h))"),
}


def replay(project):
    lib = project / ".lake/packages/mathlib"
    if check_output(["git", "rev-parse", "HEAD"], cwd=lib, text=True).strip() != MATHLIB:
        raise ValueError("expected mathlib " + MATHLIB)
    tools = Path.home() / ".elan/bin"
    lake = str(tools / "lake") if (tools / "lake").exists() else "lake"
    lean = str(tools / "lean") if (tools / "lean").exists() else "lean"
    path = check_output([lake, "env", "printenv", "LEAN_PATH"], cwd=project, text=True)
    env = dict(os.environ, LEAN_PATH=path.strip())
    run([lean, "+leanprover/lean4:v4.19.0", "--version"], check=True)
    with TemporaryDirectory() as tmp:
        for name, expected in DIGESTS.items():
            source = check_output(["git", "show", REV + ":" + PARENT + "/" + name], cwd=HERE)
            if sha256(source).hexdigest() != expected:
                raise ValueError("unexpected digest for " + name)
            target = Path(tmp) / name
            if name in COMPAT:
                old, new = COMPAT[name]
                if source.count(old.encode()) != 1:
                    raise ValueError("ambiguous compatibility change")
                source = source.replace(old.encode(), new.encode())
            target.write_bytes(source)
        run([sys.executable, "-B", str(Path(tmp) / "words.py")], check=True)
        for file in [Path(tmp) / "Shears.lean", Path(tmp) / "Weights.lean", HERE / "Cuts.lean"]:
            print(file.name, flush=True)
            run([lean, "+leanprover/lean4:v4.19.0", "--trust=0", "-DwarningAsError=true",
                 str(file)], cwd=project, env=env, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("project", type=Path, help="built Lean project with pinned mathlib")
    replay(parser.parse_args().project.resolve())
