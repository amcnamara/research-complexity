"""Rebuild the width argument under the checkout's pinned Lean toolchain."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
LEAN = next(p / "lean" for p in HERE.parents if (p / "lean/lean-toolchain").exists())
BIN = Path.home() / ".elan/bin/lean"
PACKAGES = Path.home() / "Workspace/math/.lake/packages"

def main():
    with TemporaryDirectory(dir=HERE, prefix=".width-") as scratch:
        paths = [scratch, *sorted(str(p) for p in PACKAGES.glob("*/.lake/build/lib/lean"))]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))
        command = [BIN, "--trust=0", "-DwarningAsError=true", "-j2", f"--root={HERE}"]
        subprocess.run([BIN, "--version"], cwd=LEAN, env=env, check=True)
        for name in ("Width", "Cancellation", "Boxes", "Assembly", "Observation", "Fibres", "Hybrid"):
            subprocess.run([*command, "-o", Path(scratch) / f"{name}.olean",
                            HERE / f"{name}.lean"], cwd=LEAN, env=env, check=True)

if __name__ == "__main__":
    main()
