"""Run the approved lift and both independent Std checks from any working directory."""
from hashlib import sha256
from pathlib import Path
from shutil import copyfile
from subprocess import check_output, run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
REVISION = "77c773cf3b3473c8a9b6161e58d933cd1cc54521"
PARENT = "programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-pairs/Lift.lean"
DIGEST = "5298e0940ace43c768c4d263d9d95fa5b8b5f8d0ddc9af849d803076ed43403c"


def main():
    source = check_output(["git", "show", REVISION + ":" + PARENT], cwd=HERE)
    if sha256(source).hexdigest() != DIGEST:
        raise ValueError("unexpected parent lift")
    elan = Path.home() / ".elan/bin/lean"
    lean = [str(elan) if elan.exists() else "lean", "+leanprover/lean4:v4.19.0"]
    run([*lean, "--version"], check=True)
    with TemporaryDirectory() as scratch:
        (Path(scratch) / "Lift.lean").write_bytes(source)
        for name in ["Lift.lean", "Path.lean", "Padding.lean"]:
            if name != "Lift.lean":
                copyfile(HERE / name, Path(scratch) / name)
            print(name, flush=True)
            run([*lean, "--trust=0", "-DwarningAsError=true", name], cwd=scratch, check=True)


if __name__ == "__main__":
    main()
