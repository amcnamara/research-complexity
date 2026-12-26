"""Finite physical-leaf checks. Run with python3.13 -B channels.py and NumPy."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

import numpy as np


def channel(*rows):
    assert len(set(map(len, rows))) == 1
    return tuple(tuple(F(a, sum(row)) for a in row) for row in rows)


def tv(p, q):
    return sum(abs(a-b) for a, b in zip(p, q)) / 2


def event(pair):
    # The dual-rail input polarities are fixed before looking at the channel.
    left, right = pair
    for i, j in product(range(len(left)), repeat=2):
        if left[i]*right[j] and not left[j]*right[i]:
            return i, j
    return None


def probability(rows, output):
    return prod(row[letter] for row, letter in zip(rows, output, strict=True))


def root_tests(rows0, rows1, separation, counts):
    # One latent fair bit, used once as a singleton and twice as a copy.
    for multiplicity in (1, 2):
        target = []
        for rows in (rows0, rows1):
            joint = np.asarray(1.)
            for row in rows*multiplicity:
                joint = np.multiply.outer(joint, np.array(row, dtype=float))
            target.append(joint)
        root = np.sqrt((target[0]+target[1])/2)
        n = root.ndim
        for mask in range(1, 1 << (n-1)):  # last site always on the right
            left = [i for i in range(n) if mask >> i & 1]
            right = [i for i in range(n) if i not in left]
            size = root.shape[0]**len(left)
            matrix = root.transpose(left+right).reshape(size, -1)
            norm2 = np.linalg.svd(matrix, compute_uv=False)[0]**2
            assert norm2 <= 1-float(separation**4/4) + 1e-12
            counts["svd_splits"] += 1


def examine(rows, counts):
    counts["channels"] += 1
    present = [i for i in range(len(rows[0])) if any(row[i] for row in rows)]
    full = all(row[i] for row in rows for i in present)
    # Drop independent positions only after fixing the clock.
    pairs = [(rows[0], row) for row in rows[1:] if row != rows[0]]
    witnesses = [event(pair) for pair in pairs]
    assert full == all(w is None for w in witnesses)
    if full:
        counts["common_support"] += 1
        return
    counts["different_support"] += 1
    counts["independent_removed"] += len(rows)-1-len(pairs)
    c = [w if w is not None else tuple(next(i for i, p in enumerate(row) if p)
                                      for row in pair)
         for pair, w in zip(pairs, witnesses)]
    inputs = [tuple(row for pair in pairs for row in pair[::step]) for step in (1, -1)]
    outputs = [tuple(y for pair in c for y in pair[::step]) for step in (1, -1)]
    matrix = [[probability(x, w) for w in outputs] for x in inputs]
    p = matrix[0][0]
    assert p > 0 and matrix == [[p, 0], [0, p]]
    # Check all address/payload combinations including inactive codes.
    for bits in product((0, 1), repeat=6):
        expected = prod(matrix[i][i] for i in bits)
        assert expected == p**6
        assert all(not matrix[i][1-i] for i in bits)
        counts["complete_frames"] += 1
    root_tests(*inputs, min(tv(*pair) for pair in pairs), counts)


def adjacency_tests(width, counts):
    # Both parity tests on P=4, counting every two-sided split (mod flip).
    n = 4*width
    for mask in range(1, 1 << (n-1)):
        crossed = (mask ^ (mask >> 1)).bit_count()
        good = []
        for groups in ((2, 2), (1, 2, 1)):
            offset, hit = 0, 0
            for length in groups:
                top = (1 << (length*width))-1
                hit += (mask >> offset & top) not in (0, top)
                offset += length*width
            good.append(hit)
        assert 0 < crossed <= 2*(2*width-1)*max(good)
        counts["adjacency_splits"] += 1


def phase_tests(length, counts):
    for phase in range(length):
        for n in range(10*length+1):
            start = (-phase) % length
            complete = len(range(start, n-length+1, length))
            assert complete >= max(0, n//length-1)
            counts["phase_length_pairs"] += 1


def adverse_controls():
    # Blind restriction to either certificate can cost one bit per pair.
    for m in range(1, 8):
        x = np.arange(1 << m)
        amplitude = np.ones((len(x), len(x)))
        assert np.linalg.matrix_rank(amplitude) == 1
        restricted = amplitude * ((x[:, None] ^ x[None, :]) == len(x)-1)
        assert np.linalg.matrix_rank(restricted) == 2**m
    # A one-sided miss can be made arbitrarily frequent.
    for a in (1, 7, 10**9):
        rows = channel((a-1, 1), (1, 0))
        assert probability(rows, event(rows)) == F(1, a)
        erased = channel((1, 0, a-1), (0, 1, a-1))
        assert probability(erased, (0, 1)) == F(1, a*a)
        replaced = channel((2*a-1, 1), (1, 2*a-1))
        assert event(replaced) is None
    # The reference sees every symbol and the others omit different ones.
    assert event(channel((1, 1), (1, 0))) == (1, 0)
    assert event(channel((1, 1), (0, 1))) == (0, 1)


if __name__ == "__main__":
    counts = Counter()
    grid = [(i, 4-i) for i in range(5)]
    for rows in product(grid, repeat=3):
        examine(channel(*rows), counts)
    for rows in (
        ((1, 0, 3), (0, 1, 3)),               # visible erasure
        ((1, 0, 0), (1, 1, 0)),               # one-sided, globally absent third
        ((1, 3, 0), (3, 1, 0)),               # same support, nonidentical rows
        ((1, 1, 1), (1, 1, 1), (1, 0, 3)),   # independent positions
        ((1, 1, 1), (1, 2, 3), (1, 0, 3)),   # informative companion
    ):
        examine(channel(*rows), counts)
    for width in (2, 4):
        adjacency_tests(width, counts)
        phase_tests(6*width, counts)
    adverse_controls()
    print(dict(counts))
    print("passed: exclusive outputs, no false certificates, all splits, clock, controls")
