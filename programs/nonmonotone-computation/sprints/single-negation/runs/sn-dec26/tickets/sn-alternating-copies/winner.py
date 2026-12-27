"""Replay the additional winner bound with the repository Lean toolchain."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean" / "lean-toolchain").exists())
LEAN = os.environ.get("LEAN", str(Path.home() / ".elan" / "bin" / "lean"))


PIN = "7dad13720eedd71d7d4ab074553834a98587141e"
REPORT = "programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/OuterFunctions.lean"


def replay():
    with TemporaryDirectory() as directory:
        work = Path(directory).resolve()
        env = dict(os.environ, LEAN_PATH=str(work))
        for name in ("Interval", "OuterFunctions", "Winner"):
            source = work / (name + ".lean")
            if name == "OuterFunctions":
                source.write_bytes(subprocess.check_output(
                    ["git", "show", PIN + ":" + REPORT], cwd=ROOT))
            else:
                source.write_bytes((HERE / source.name).read_bytes())
            cmd = [LEAN, "--trust=0", "-DwarningAsError=true", "--root=" + str(work),
                   "-o", str(work / (name + ".olean")), str(source)]
            result = subprocess.run(cmd, env=env, cwd=ROOT / "lean",
                                    text=True, stdout=subprocess.PIPE)
            print(result.stdout, end="")
            result.check_returncode()
            if "sorryAx" in result.stdout:
                raise ValueError("unexpected axiom")


if __name__ == "__main__":
    replay()
