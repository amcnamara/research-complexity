"""Replay the two pinned Std files and the stopped-tree check in isolation."""

from hashlib import sha256
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
REV = "beb89e357aac099794c7f572a173fb3024c848a6"
PARENT = "programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic"
DIGEST = {
    "Dyadic.lean": "d469726030b3df4cf8b1909f467d5ebc19af107e177e3820391fa044757b7e70",
    "Schedule.lean": "c008086456295b76c9b966249ede521816c36242ab591ba79ca61653733ac280",
}


def main():
    elan = Path.home() / ".elan/bin/lean"
    lean = [str(elan) if elan.exists() else "lean", "+leanprover/lean4:v4.19.0"]
    subprocess.run(lean + ["--version"], check=True)
    with TemporaryDirectory() as tmp:
        for name, digest in DIGEST.items():
            source = subprocess.check_output(
                ["git", "show", f"{REV}:{PARENT}/{name}"], cwd=HERE
            )
            if sha256(source).hexdigest() != digest:
                raise ValueError(f"pin mismatch for {name}")
            (Path(tmp) / name).write_bytes(source)
        shutil.copyfile(HERE / "Stopped.lean", Path(tmp) / "Stopped.lean")
        for name in [*DIGEST, "Stopped.lean"]:
            print(name, flush=True)
            args = ["--trust=0", "-DwarningAsError=true"]
            if name == "Dyadic.lean":
                args += ["-o", "Dyadic.olean"]
            subprocess.run(
                lean + args + [name], cwd=tmp, env=dict(os.environ, LEAN_PATH=tmp),
                check=True,
            )


if __name__ == "__main__":
    main()
