"""Finite checks for closure.md. Run with assertions enabled.

The column helpers in the pinned sb-marginals/finite.py use bit x for row x.
For the rank calculation we encode a row as the integer whose bit i is
column i. Fraction-free elimination is over the rationals, hence exact.
"""

from collections import defaultdict
from itertools import combinations, permutations, product
from math import comb, gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sb-marginals"))
from finite import admissible, column, digits, histogram
sys.path.pop(0)


def subsets(c, degree):
    for size in range(degree + 1):
        for subset in combinations(range(c), size):
            yield sum(1 << i for i in subset)


def rank(rows, masks):
    basis = {}
    for row in rows:
        vector = [int(row & mask == mask) for mask in masks]
        for pivot, bit in enumerate(vector):
            if not bit:
                continue
            if pivot not in basis:
                basis[pivot] = vector
                break
            old = basis[pivot]
            scale = gcd(old[pivot], bit)
            for j in range(pivot, len(vector)):
                vector[j] = (old[pivot] // scale) * vector[j] - (bit // scale) * old[j]
    return len(basis)


def check_group(tables, c, degree):
    m = len(tables[0])
    rows = set().union(*tables)
    masks = tuple(subsets(c, degree))
    r = rank(rows, masks)
    assert r == rank(tables[0], masks) <= m
    q = 1
    while comb(q * degree, degree) <= m:
        q += 1
    assert len(rows) <= r**q
    assert sum(comb(len(rows).bit_length() - 1, j) for j in range(degree + 1)) <= r
    choices = [len(set(col)) for col in zip(*tables)]
    assert sum(choices) == len(rows)
    assert len(tables) <= prod(choices)
    return len(rows), r


def exhaustive():
    """Every allowed a=3,w=2 table. Equal all-one keys must give equal full histograms."""
    m = 8
    base = digits(3) + (0,)
    allowed = [f for f in range(256) if admissible(base + (f,), m)]
    groups = defaultdict(list)
    profiles = {}
    for f, g in permutations(allowed, 2):
        cols = base + (f, g)
        if not admissible(cols, m):
            continue
        key = bytes(c.bit_count() for c in cols) + bytes(
            (u & v).bit_count() for u, v in combinations(cols, 2))
        full = bytes(histogram(cols, m, 2))
        assert profiles.setdefault(key, full) == full
        rows = tuple(sum(((c >> x) & 1) << i for i, c in enumerate(cols)) for x in range(m))
        groups[key].append(rows)
    assert sum(map(len, groups.values())) == 61008
    assert len(set(profiles.values())) == len(groups) == 31009
    sizes = [check_group(tables, 6, 1) for tables in groups.values()]
    print(f"a=3 w=2: {len(groups)} profiles, max tables {max(map(len, groups.values()))}, "
          f"max union and its rank {max(sizes)}")


def padded(k, switches, active=8, pads=3):
    """Four blocks, each switch complements parity on the even local addresses."""
    ell = k + 1
    a = ell + 2
    m, h = 1 << a, 1 << ell
    assert active <= h // 2 and pads <= 4
    assert len(switches) == 4

    def bit(x, j):
        block, v = divmod(x, h)
        if j == 0:
            return v % 2 == 0 and (v.bit_count() ^ switches[block]) & 1
        return v == 2*j - 1

    cols = (digits(a) + (0,) + tuple(column(m, lambda x: bit(x, j)) for j in range(active))
            + tuple(column(m, lambda x: x // h == i) for i in range(pads)))
    assert admissible(cols, m)
    return [tuple((c >> x) & 1 for c in cols) for x in range(m)]


def check_padded(k):
    tables = [padded(k, switches) for switches in product((0, 1), repeat=4)]
    m, c = len(tables[0]), len(tables[0][0])
    full = (1 << m) - 1
    profiles = set()
    words = []
    for table in tables:
        cols = tuple(column(m, lambda x: table[x][i]) for i in range(c))
        signed = tuple(b | ((b ^ full) << m) for b in cols)
        hist = tuple(histogram(cols, m, k))
        profiles.add((hist, tuple(histogram(signed, 2*m, k))))
        # Pin each padding column from a triple with the high bits.
        for block in range(4):
            keep = (cols[0] if block & 2 else full ^ cols[0])
            keep &= (cols[1] if block & 1 else full ^ cols[1])
            for j, pad in enumerate(cols[-3:]):
                assert (keep & pad).bit_count() == (m // 4 if j == block else 0)
        words.append(tuple(sum(b << i for i, b in enumerate(row)) for row in table))
    assert len(profiles) == 1 and len(set(words)) == 16
    union, r = check_group(words, c, k // 2)
    print(f"k={k} m={m} c={c}: 16 tables, {len(hist)} counts per version, "
          f"union {union}, degree-{k // 2} rank {r}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    exhaustive()
    check_padded(3)
    check_padded(4)
