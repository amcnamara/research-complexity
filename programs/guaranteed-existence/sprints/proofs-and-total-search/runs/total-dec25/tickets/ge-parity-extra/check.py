"""Finite arithmetic controls for the signed test, using only Python integers."""

from collections import Counter
from itertools import product
from math import factorial, prod


def residual(row, word):
    """One two-bit affine evaluation on one off-site three-bit word."""
    return ((row >> 6) ^ ((row & word).bit_count() & 1)
            ^ (((row >> 3) & word).bit_count() & 1) << 1)


def row_fibers():
    # All 2^8 affine maps from three input bits to two output bits.
    evaluations = [tuple(residual(row, word) for word in range(8)) for row in range(256)]
    inside = outside = 0
    for w, z, a in product(range(8), repeat=3):
        closure = {w, z, a, w ^ z ^ a}
        observations = [(row[w], row[z], row[a]) for row in evaluations]
        assert all(row[w ^ z ^ a] == x ^ y ^ b
                   for row, (x, y, b) in zip(evaluations, observations))
        for u in range(8):
            counts = Counter((o, row[u]) for o, row in zip(observations, evaluations))
            expected = 4 ** (len({w, z, a}) + int(u not in closure))
            assert len(counts) == expected and set(counts.values()) == {256 // expected}
            inside += u in closure
            outside += u not in closure
    print("punctured domain, determined and independent", inside, outside)


def component():
    # Both possible endpoints on every two-site input. The third tag
    # is read by the extra source at the zero observation.
    counts = Counter()
    for x, y in product(range(256), repeat=2):
        def observed(word):
            return residual(x, word), residual(y, word)

        zero = (0, 0)
        forward, back = observed(1) == zero, observed(2) == zero
        if not (forward and back):
            counts["isolated"] += 1
            continue
        counts["edges"] += 1
        report = 4 if observed(4) == zero else 1
        # All words used here are nonzero at each site.
        assert observed(report) == zero and observed(2) == zero
        if report == 4:
            counts["third tag reported"] += 1
            assert observed(7) == zero
    assert counts == {"edges": 256, "third tag reported": 16, "isolated": 65280}
    print("component", dict(counts))


def recurrence(matrix, available, k):
    if not matrix:
        return 1
    row, rest = matrix[0], matrix[1:]
    return (sum(row[u] * recurrence(rest, available - {u}, k) for u in available)
            - k * recurrence(rest, available, k + 1))


def expanded(matrix, available):
    # Independent partial-injection enumeration at starting parameter one.
    total = 0
    for labels in product([None, *available], repeat=len(matrix)):
        used = [v for v in labels if v is not None]
        if len(used) != len(set(used)):
            continue
        holes = len(matrix) - len(used)
        total += ((-1)**holes * factorial(holes)
                  * prod(row[v] for row, v in zip(matrix, labels) if v is not None))
    return total


def cancellation():
    # Column zero is a valid answer, with every factor one.
    rows = [(1, -3, 1, 0, -1), (1, 1, -1, 1, 0),
            (1, 0, 0, -3, 1), (1, 1, 1, 1, 1)]
    tags = set(range(5))
    cases = 0
    for n in range(5):
        for matrix in product(rows, repeat=n):
            got = recurrence(matrix, tags, 1)
            assert got == expanded(matrix, tags) == recurrence(matrix, tags - {0}, 0)
            cases += 1
    print("recurrence, direct expansion and deletion agree", cases)
    # Conditional on the three zero observations, all four surviving
    # columns are one. This is the reduced calculation from the proof.
    means = [expanded([(1,)*4]*n, range(4)) for n in range(1, 5)]
    assert means == [3, 6, 6, 0]
    print("conditional means for one through four groups", means)


if __name__ == "__main__":
    row_fibers()
    component()
    cancellation()
