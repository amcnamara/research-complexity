"""Replay both cost proofs with the repository Lean toolchain."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean" / "lean-toolchain").exists())
LEAN = os.environ.get("LEAN", str(Path.home() / ".elan" / "bin" / "lean"))


def replay():
    with TemporaryDirectory() as directory:
        work = Path(directory).resolve()
        env = dict(os.environ, LEAN_PATH=str(work))
        for name in ("Interval", "Outer"):
            source = work / (name + ".lean")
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
