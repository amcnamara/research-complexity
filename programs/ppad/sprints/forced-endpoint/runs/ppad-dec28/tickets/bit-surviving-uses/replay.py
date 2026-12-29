"""Check this ticket's Lean lemmas with the repository toolchain and mathlib."""
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip())
MODULES = ("Cube", "Basin", "Walk", "Recurrence", "Verify", "Hits", "Control", "Cut")


def main():
    lean = Path.home() / ".elan/bin/lean"
    workspace = ROOT / "lean"
    packages = (ROOT.parent / "math/.lake/packages").glob("*/.lake/build/lib/lean")
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, LEAN_PATH=os.pathsep.join([tmp, *map(str, packages)]))
        subprocess.run([lean, "--version"], cwd=workspace, env=env, check=True)
        for name in MODULES:
            print(name, flush=True)
            result = subprocess.run([
                lean, "-j", "2", "--trust=0", "-DwarningAsError=true", f"--root={HERE}",
                "-o", Path(tmp) / f"{name}.olean", HERE / f"{name}.lean",
            ], cwd=workspace, env=env, check=True, stdout=subprocess.PIPE, text=True)
            print(result.stdout, end="", flush=True)
            if "sorryAx" in result.stdout or "axiom" not in result.stdout:
                raise ValueError("Check printed axioms")


if __name__ == "__main__":
    main()
