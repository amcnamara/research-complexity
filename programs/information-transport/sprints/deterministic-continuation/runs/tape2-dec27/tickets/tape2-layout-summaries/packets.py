"""Exhaustive small packet decompositions and exact slack. Only abstract bit arrays."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random


def mask(positions):
    return sum(1 << i for i in positions)


def project(x, positions):
    return sum(((x >> i) & 1) << k for k, i in enumerate(positions))


def parity(x, mat):
    return sum(((x & a).bit_count() % 2) << k for k, a in enumerate(mat))


def check(shape, shift, allowed, mat, m, totals):
    rows, q, w = shape
    cells = range(rows * q)
    left = mask(i for i in cells if i % q < q // 2)
    right = mask(cells) ^ left
    packets = [mask(i for i in cells if i // q // m == group and
                    (i % q < q // 2) == side)
               for group in range((rows + m - 1) // m) for side in (True, False)]
    blocks = [[r*q + (shift + j + k) % q for k in range(w)]
              for r in range(rows) for j in range(0, q, w)]
    seam = sum(mask(s) for s in blocks if mask(s) & left and mask(s) & right)
    assert seam.bit_count() <= 2 * w * rows
    assert sum(packets) == left + right
    assert len(allowed) == len(blocks)
    fine = [x for x in range(1 << (rows*q))
            if all(a >> project(x, block) & 1 for block, a in zip(blocks, allowed))]
    assert len(fine) == prod(a.bit_count() for a in allowed)
    parts, no_seam, no_partial = (defaultdict(set) for _ in range(3))
    for x in fine:
        partial = tuple(parity(x & p, mat) for p in packets)
        code = 0
        for y in partial:
            code ^= y
        assert code == parity(x, mat)
        parts[code, x & seam, partial].add(x)
        no_seam[code, partial].add(x)
        no_partial[code, x & seam].add(x)

    def rectangular(box):
        return prod(len({x & p for x in box}) for p in packets) == len(box)

    totals["cases"] += 1
    totals["seam needed"] += any(not rectangular(v) for v in no_seam.values())
    totals["partial needed"] += any(not rectangular(v) for v in no_partial.values())
    totals["nonempty boxes"] += len(parts)
    assert len(parts) <= 1 << (seam.bit_count() + len(packets)*len(mat))
    assert sum(map(len, parts.values())) == len(fine)
    for e in parts.values():
        assert rectangular(e)
        for reverse in (True, False):
            pairs = [(i, i//q*q + (q-1 - i % q if reverse else q//2 + i % q))
                     for i in cells if i % q < q//2]
            hits = [x for x in e if all((x >> i ^ x >> j) & 1 for i, j in pairs)]
            mixed = {(x & left) | (y & right) for x in hits for y in hits}
            assert mixed <= e and len(mixed) == len(hits)**2
            totals["distinct donor pairs"] += len(mixed) - len(hits)
            totals["tight nontrivial"] += len(hits) >= 2 and len(mixed) == len(e)


def slack():
    # Test the larger transcript budget used in cover.md.
    loss = (F(1, 5) - F(1, 1024))/2 - F(66, 4096) - F(1, 64) - F(1, 24) - F(1, 512)
    assert loss > F(1, 48)
    assert F(8192, 48) - 132 - 33 > 5
    assert F(64, 48) - 1 > 0
    print("rate before b and H", loss, "margin", loss - F(1, 48))


if __name__ == "__main__":
    slack()
    all_small = Counter()
    for shift, f, g, u, v in product(range(2), range(1, 16), range(1, 16),
                                     range(16), range(16)):
        check((1, 4, 2), shift, (f, g), (u, v), 1, all_small)
    print("one row", dict(all_small))
    varied = Counter()
    rng = Random(23)
    for run in range(3000):
        shape = [(2, 4, 2), (3, 4, 2), (1, 8, 2)][run % 3]
        qrows, qsize, width = shape
        a = [rng.randrange(1, 16) for _ in range(qrows*qsize//width)]
        if run % 13 == 0:
            a = [15] * len(a)
        matrix = [rng.randrange(1 << (qrows*qsize)) for _ in range(run // 3 % 4)]
        check(shape, run % 2, a, matrix, 1 + run // 4 % 2, varied)
    print("varied", dict(varied))
