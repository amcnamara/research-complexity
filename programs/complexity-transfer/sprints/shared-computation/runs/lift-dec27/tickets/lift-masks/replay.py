"""Check the exact mask bound and physical sink theorem in a clean directory.

Adapted from the lift-certificates replay at e584c0b0abc8c3d32dbfa298c7e7aa3a94a1f292.
"""

from pathlib import Path
import os
import subprocess
import sys
import tempfile

MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
MODULES = "Costs Mass Cubes Weighted Mode Layer Cover".split()
THEOREMS = {"Weighted": "forbidden", "Layer": "largeRectangle", "Cover": "sinks"}
TICKET = Path(__file__).resolve().parent


def replay(workspace):
    env = os.environ.copy()
    env.pop("LEAN_PATH", None)

    def output(*args):
        return subprocess.check_output(args, env=env, cwd=workspace, text=True).strip()

    dep = workspace / ".lake/packages/mathlib"
    if output("git", "-C", dep, "rev-parse", "HEAD") != MATHLIB:
        raise SystemExit("Expected Mathlib at " + MATHLIB)
    if output("git", "-C", dep, "status", "--porcelain", "--untracked-files=no"):
        raise SystemExit("Tracked Mathlib edits found")
    version = output("lean", "--version")
    if "version 4.19.0," not in version:
        raise SystemExit(version)
    print(version, flush=True)
    paths = output("lake", "env", "printenv", "LEAN_PATH").split(os.pathsep)
    paths = [p for p in paths if p and (workspace / p).resolve() != workspace / ".lake/build/lib/lean"]
    with tempfile.TemporaryDirectory() as tmp:
        env["LEAN_PATH"] = os.pathsep.join([tmp, *paths])
        for module in MODULES:
            command = [
                "lean", "-j", "1", "-DwarningAsError=true", "--root=" + str(TICKET),
                "-o", Path(tmp) / (module + ".olean"), TICKET / (module + ".lean"),
            ]
            print(module, flush=True)
            result = subprocess.run(command, env=env, cwd=workspace, text=True, stdout=subprocess.PIPE)
            report = result.stdout.strip()
            if report:
                print(report, flush=True)
            result.check_returncode()
            if "sorryAx" in report:
                raise SystemExit("Incomplete proof")
            if module in THEOREMS:
                expected = (
                    f"'Masks.{THEOREMS[module]}' depends on axioms: "
                    "[propext, Classical.choice, Quot.sound]"
                )
                if report != expected:
                    raise SystemExit("Check the dependency report for " + module)
    print("Clean replay passed")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Expected a Lake workspace path with the pinned Mathlib build")
    replay(Path(sys.argv[1]).resolve())
