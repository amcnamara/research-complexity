"""Exact local checks for paired triangles. Only balanced row incidences enter."""

from collections import Counter
from itertools import combinations


def check(r):
    n = 4 * r
    x = frozenset(range(2 * r))
    y = frozenset(range(2 * r, n))
    triples = [(x, 0, 2*r+1, 2*r+2), (y, 2*r, 1, 2)]
    # Both halves are symmetric under renaming the positions.
    # The two triples use six distinct positions.
    A = 1 << (128 * n*n - 1).bit_length()
    assert 128 * n*n <= A < 256 * n*n

    def numerator(d, z):
        q = len(d & z)
        return q * (2 * r - q)

    signs = Counter()
    centers = 0
    for positions in combinations(range(n), 2*r):
        d = frozenset(positions)
        centers += 1
        row = []
        for label, i, j, ell in triples:
            zj = (label - {i}) | {j}
            zl = (label - {i}) | {ell}
            b = numerator(d, label)
            t = A * (numerator(d, zj) - numerator(d, zl)) + 2*b
            if d in (x, y):
                assert b == t == 0
            else:
                assert b > 0 and abs(t) > b
                for side in [-1, 1]:
                    assert len({0, side*t, -b}) == 3
            if len(d & x) == r:
                gap = (len(d & zj)-r)**2 - (len(d & zl)-r)**2
                assert gap == (int(j in d)-int(ell in d))*(1-2*int(i in d))
                row.append(gap)
        if row:
            signs[tuple(row)] += 1
    for axis in range(2):
        law = Counter()
        for pair, count in signs.items():
            law[pair[axis]] += count
        assert law[-1] == law[1] and 4*law[1] >= sum(law.values())
    for signal in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        assert signs[signal] > 0
    return centers, sum(signs.values())


if __name__ == "__main__":
    print("balanced centers and joint mark counts by r")
    for size in (2, 3, 4):
        print(size, *check(size))
