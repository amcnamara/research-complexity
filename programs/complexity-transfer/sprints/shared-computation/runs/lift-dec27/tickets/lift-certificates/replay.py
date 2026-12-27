"""Replay the paired terminal proof with the pinned Lean and a built Mathlib checkout."""

from pathlib import Path
import os
import subprocess
import sys
import tempfile

MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
MODULES = "Agreement Mixtures Plant Fragments Second Compress Terminal".split()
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
            report = output(*command)
            if report:
                print(report, flush=True)
            if "sorryAx" in report:
                raise SystemExit("Incomplete proof")
    if "Posterior.fullImage" not in report:
        raise SystemExit("Missing final dependency report")
    print("Clean replay passed")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Expected a Lake workspace path with the pinned Mathlib build")
    replay(Path(sys.argv[1]).resolve())
