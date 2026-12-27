"""Check the switch restriction lemmas with the checkout's pinned Lean."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[7]
SOURCE = HERE.parent / "tape2-source"
REV = "c84c83f65b2f928ee26f1b5ff192483c34b193fa"


def check():
    with TemporaryDirectory() as build:
        for name in ("Loss", "Axes", "Switch", "Charges", "Exact"):
            dependency = name in ("Loss", "Axes")
            directory = SOURCE if dependency else HERE
            file = directory / (name + ".lean")
            if dependency:
                target = f"{REV}:{file.relative_to(ROOT)}"
                frozen = subprocess.check_output(["git", "show", target], cwd=ROOT)
                if file.read_bytes() != frozen:
                    raise RuntimeError(f"Unexpected change to {file}")
            command = [Path.home() / ".elan/bin/lean", "--trust=0", "-j2",
                       "-DwarningAsError=true", f"--root={directory}"]
            if name != "Exact":
                command += ["-o", Path(build) / (name + ".olean")]
            subprocess.run([*command, file], cwd=ROOT / "lean", check=True,
                           env={**os.environ, "LEAN_PATH": build})


if __name__ == "__main__":
    check()
