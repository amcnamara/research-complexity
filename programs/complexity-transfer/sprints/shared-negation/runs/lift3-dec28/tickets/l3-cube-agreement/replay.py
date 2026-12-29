"""From the checkout root, using the pinned Lean toolchain and built Mathlib."""
import os
from pathlib import Path
from subprocess import run
import sys

root = Path.cwd()
folder = Path(__file__).resolve().parent


def formal():
    lean = str(Path.home() / ".elan/bin/lean")
    packages = Path(os.environ.get("MATH_PACKAGES", Path.home() / "Workspace/math/.lake/packages"))
    libs = sorted(packages.glob("*/.lake/build/lib/lean"))
    if not libs:
        raise FileNotFoundError("Set MATH_PACKAGES to the built Mathlib packages directory")
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, libs)))
    for name in ("Delay.lean", "Pivot.lean"):
        result = run([lean, "-j2", "--trust=0", "-DwarningAsError=true", str(folder/name)],
                     cwd=root/"lean", env=env, text=True, capture_output=True)
        print(result.stdout, result.stderr, end="", flush=True)
        result.check_returncode()
        if "sorryAx" in result.stdout + result.stderr:
            raise AssertionError("unexpected axiom")


if __name__ == "__main__":
    formal()
    for script in ("chains", "interval", "delay", "loads", "same"):
        run([sys.executable, "-B", str(folder/(script+".py"))], check=True)
    run(["node", "graph/github_math.cjs", *map(str, sorted(folder.glob("*.md")))],
        check=True)
