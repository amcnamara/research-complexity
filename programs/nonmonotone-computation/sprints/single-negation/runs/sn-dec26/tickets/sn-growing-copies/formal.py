"""Compile the pinned pruning library and the receiving proofs in a temporary path."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], text=True, cwd=HERE
).strip())
PIN = "66995a67ec90014b9763ae37f09b6998597a6203"
LIBRARY = "programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/Cross.lean"
LEAN = os.environ.get("LEAN", str(Path.home() / ".elan" / "bin" / "lean"))


def replay(files):
    with TemporaryDirectory() as temporary:
        work = Path(temporary).resolve()
        env = dict(os.environ, LEAN_PATH=str(work))
        cmd = [LEAN, "--trust=0", "-DwarningAsError=true", "--root=" + str(work)]
        (work / "Cross.lean").write_bytes(subprocess.check_output(
            ["git", "show", PIN + ":" + LIBRARY], cwd=ROOT))
        result = subprocess.run(
            cmd + ["-o", str(work / "Cross.olean"), str(work / "Cross.lean")],
            cwd=ROOT / "lean", env=env, text=True, stdout=subprocess.PIPE)
        if result.returncode:
            print(result.stdout)
            result.check_returncode()
        for path in files:
            local = work / path.name
            local.write_bytes(path.read_bytes())
            subprocess.run(cmd + [str(local)], cwd=ROOT / "lean", env=env, check=True)


if __name__ == "__main__":
    replay([HERE / name for name in sys.argv[1:]] or sorted(HERE.glob("*.lean")))
