"""Replay CHECK's four assertions with the omitted Lean source restored.

From the repository root run this file with Python 3.10+ and assertions on.
The historical check uses Lean 4.19.0 and the Mathlib project in ../math
or MATHLIB_PROJECT. No file in the closed ticket directory is needed.
"""

from hashlib import sha256
from pathlib import Path
from subprocess import check_output, run
from sys import executable
from tempfile import TemporaryDirectory


REVIEW = "93178236d281d34fdcd44b95e4b60c4cac837104"
FOLDER = "programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-advantage"
DIRECT = "e751baea1689b15d45754aa69127bf8110f25e479e48f6b62081cbffa49d32a6"


def replay():
    source = Path(__file__).with_name("Direct.lean").read_bytes()
    if sha256(source).hexdigest() != DIRECT:
        raise ValueError("Unexpected Direct.lean content")
    with TemporaryDirectory(prefix="advantage-review-") as temp:
        folder = Path(temp)
        for name in ("check.py", "controls.py", "gates.py", "Copies.lean",
                     "Grid.lean", "Mean.lean", "Tape.lean"):
            data = check_output(["git", "show", f"{REVIEW}:{FOLDER}/{name}"])
            (folder / name).write_bytes(data)
        (folder / "Direct.lean").write_bytes(source)
        run([executable, "-B", str(folder / "check.py")], check=True)


if __name__ == "__main__":
    replay()
