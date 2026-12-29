"""Replay all checks for the ticket, including the count comparison."""
import subprocess
import sys

import replay


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Run with assertions enabled")
    for script in ("triples.py", "blocks.py", "laws.py", "boundary.py"):
        print(script, flush=True)
        subprocess.run([sys.executable, "-B", replay.HERE / script], cwd=replay.HERE, check=True)
    replay.MODULES += ("Signs",)
    replay.main()
