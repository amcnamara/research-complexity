"""Author checks for aggregate literal use, with no global limit in the price test."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import shutil
import subprocess
import sys


def bias():
    # The static last column can be one high-use bit repeated
    # elsewhere. The two movable bits have six occurrences each.
    rows = [
        [(0, 0), (0, 1), (1, 0), (1, 1), 0],
        [(1, 1), (1, 0), (0, 0), (0, 0), 1],
        [(1, 0), (0, 0), (0, 1), (1, 0), 1],
    ]
    w = len(rows[0])
    where = defaultdict(list)
    for i, row in enumerate(rows):
        for j, entry in enumerate(row):
            if isinstance(entry, tuple):
                where[entry[0]].append((i, j, entry[1]))
    assert set(map(len, where.values())) == {6}
    cases = 0
    for i, row in enumerate(rows):
        averages = []
        for owners in product(where[0], where[1]):
            count = sum(f == i for f, _, _ in owners)
            outside = sorted({(f, j) for f, j, _ in owners if f != i})
            for neighbours in product(range(2), repeat=len(outside)):
                template = dict(zip(outside, neighbours))
                values = []
                for own in product(range(2), repeat=w):
                    template.update({(i, j): x for j, x in enumerate(own)})

                    def value(slot):
                        if isinstance(slot, int):
                            return slot
                        f, col, sign = owners[slot[0]]
                        return template[f, col] ^ sign ^ slot[1]

                    values.append(sum(value(slot) == bit for slot, bit in zip(row, own)))
                    cases += 1
                assert 2*sum(values) == len(values)*(w+count)
                assert sum((2*y-w-count)**2 for y in values) <= len(values)*4*14*w
            averages.append(Fraction(w+count, 2))
        assert sum(averages)/len(averages) == Fraction(w, 2)+Fraction(4, 12)
    print(cases, "conditional template trials with six copies")


def price():
    # Distinguish truth/exception losses from complete argument profiles.
    tests = tight = 0
    for uses in product((3, 4, 5, 6, 7, 8, 12, 5000), repeat=5):
        d = sum(n > 3 for n in uses)
        x = sum(n for n in uses if 4 <= n <= 6)
        spare = sum(uses)-3*len(uses)
        assert 64*d <= 12*x+16*spare
        tests += 1
        tight += 64*d == 12*x+16*spare
    # The assignment of all exceptional positions to just one
    # activity class is allowed.
    for d in range(65):
        for active in range(d+1):
            assert 60*d+4*active+3*(d-active) <= 64*d
    assert Fraction(216-32*3, 33) == Fraction(40, 11)
    assert Fraction(216, 65) > 3
    print(tests, "profiles,", tight, "tight in the use calculation")


def selector():
    # Positions 0..3 are marked. Reuse any of the two other bits
    # in all remaining slots. No duplicate of a mark in this list.
    cases = 0
    for assignment in product((-1, 0, 1, 2), repeat=4):
        loads = Counter(assignment)
        assert sum(loads[f] > 2 for f in range(3)) <= 1
        for f in range(3):
            if loads[f] > 2:
                continue
            bits = [j for j, field in enumerate(assignment) if field == f]
            bits += [4, 5] * 2
            images = {tuple(x[j] ^ (c % 2) for c, j in enumerate(bits))
                      for x in product(range(2), repeat=6)}
            assert len(images) <= 2**(6-2)
            cases += 1
    print(cases, "nondominant name ranges with repeated outside bits")


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    here = Path(__file__).resolve().parent
    for script in ("pool_check.py", "reuse.py"):
        subprocess.run([sys.executable, "-B", script], cwd=here, check=True)
    bias()
    price()
    selector()
    lean = shutil.which("lean") or Path.home() / ".elan/bin/lean"
    project = next(p / "lean" for p in here.parents if (p / "lean/lean-toolchain").is_file())
    for proof in ("Pool.lean", "Tradeoff.lean"):
        subprocess.run([lean, here / proof], cwd=project, check=True)


if __name__ == "__main__":
    main()
