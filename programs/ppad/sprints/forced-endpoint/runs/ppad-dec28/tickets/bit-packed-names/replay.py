"""Replay the local checks for the three-copy length bound."""
from fractions import Fraction
from itertools import product
import shutil
from pathlib import Path
import subprocess
import sys


def charge():
    records = outside = 0
    for w in range(1, 11):
        # A real assignment of a paid child with several readers can
        # always be split over two of them, regardless of its regular slots.
        for count in range(2*w+1):
            split = (min(count, w), max(0, count-w))
            assert sum(split) == count and max(split) <= w
        for d in range(3):
            for slots in product(range(2*w + 1), repeat=d):
                t = sum(slots)
                for v in range(t + (2-d)*w + 1):
                    # If no input can account for the missing capacity,
                    # this must be a block. Set the smallest correction
                    # that the block argument would charge.
                    correction = 0
                    if d and min(slots) > w:
                        correction = max(0, v - 2*w)
                    elif v > 2*w:
                        outside += 1
                    assert 2*t + v <= (2+4*d)*w + correction
                    records += 1
    assert outside
    print(records, "row charges,", outside, "with excess allowed outside blocks")

    # Check every orientation and paid subset for one good position.
    for maps in product((0, 1), repeat=3):
        for reads in product((0, 1), repeat=3):
            r = sum(maps)
            assigned = sum(a*b for a, b in zip(maps, reads))
            unpaid = r - assigned
            regular = assigned + 3 - r if unpaid == 1 else 0
            if unpaid <= 1:
                assert 2*assigned + regular == 2*r
            assert 2*r <= 2*assigned + regular + 6*(unpaid >= 2)

    # Equality for the pooled numerical inequalities alone. These
    # values are not asserted to be realizable by a projection.
    c = Fraction(16, 9)
    uncharged_r, uncharged_j = Fraction(4, 9), Fraction(2, 3)
    n_r, n_j = 2*c - uncharged_r, 2*c - uncharged_j
    assert n_r + n_j == 6
    assert n_r == c + 2*uncharged_j and n_j == 2 + 2*uncharged_r
    assert 2*c - Fraction(7, 2) == Fraction(1, 18)
    print("numerical boundary", 2*c, "gap", 2*c - Fraction(7, 2))


def replay():
    here = Path(__file__).resolve().parent
    for script in ("joint_check.py", "packing_check.py"):
        subprocess.run([sys.executable, "-B", script], cwd=here, check=True)
    project = next(p / "lean" for p in here.parents if (p / "lean/lean-toolchain").is_file())
    lean = shutil.which("lean") or Path.home() / ".elan/bin/lean"
    for file in ("Packing.lean", "Cost.lean"):
        subprocess.run([lean, here / file], cwd=project, check=True)


if __name__ == "__main__":
    charge()
    replay()
