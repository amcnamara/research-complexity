"""Finite arithmetic for the scattered-weight transfer, with no circuit search."""

from itertools import combinations, product
from fractions import Fraction as F


def window(good, h, d, i, j, start):
    order = sorted(a for a in good if start <= a < start+h)
    count = max(0, len(order)-d+1)
    drift = sum(order[k+j]-order[k+i] for k in range(count))
    assert 0 <= drift <= (j-i)*(h-1)
    return count, drift


def smoothing():
    tests = changes = 0
    for mask in range(1 << 10):
        good = {k for k in range(10) if mask >> k & 1}
        for h in range(2, 7):
            for d in range(2, h+1):
                for i, j in combinations(range(d), 2):
                    tables = [window(good, h, d, i, j, a) for a in range(11-h)]
                    tests += len(tables)
                    totals = [sum(t for _, t in tables[w:w+3]) for w in range(len(tables)-2)]
                    for x, y in zip(totals, totals[1:]):
                        assert abs(x-y) <= (j-i)*(h-1)
                        changes += 1
                    for row, (count, _) in enumerate(tables):
                        for k in range(count):
                            positions = sorted(good.intersection(range(row, row+h)))[k:k+d]
                            padding = [z-a for a, z in enumerate(positions)]
                            assert padding == sorted(padding)
    return tests, changes


def weighted_reads():
    # All response vectors on three bits. Query bit 0, then bit 1 or bit 2.
    # The whole mask is live, theta = 1. All calculations are exact.
    words = list(product(range(2), repeat=3))
    good = {0, 1, 4, 5, 7, 8}
    f = [F(sum(window(good, 5, 2, 0, 1, w+j)[1] for j in range(3)), 15)
         for w in range(4)]
    lip = max(abs(a-b) for a, b in zip(f, f[1:]))
    tests = errors = 0
    for p in (F(1, 5), F(1, 2), F(3, 4)):
        for vector in product(range(2), repeat=8):
            y = dict(zip(words, vector))
            lhs = rhs = raw = 0
            for x in words:
                w = sum(x)
                mass = p**w * (1-p)**(3-w)
                for e in (0, 1+x[0]):
                    a, b = (x[:e]+(bit,)+x[e+1:] for bit in (0, 1))
                    raw += mass*f[w]*(y[b]-y[a])
                    lhs += mass*(f[sum(b)]*y[b]-f[sum(a)]*y[a])
                    rhs += mass*f[w]*y[x]*(x[e]-p)
            assert p*(1-p)*lhs == rhs
            assert abs(lhs-raw) <= 2*lip
            tests += 1
            errors += lhs != raw
    assert errors > 0
    return tests, errors


if __name__ == "__main__":
    print("window checks, shifts", smoothing())
    print("weighted identities, nonzero correction", weighted_reads())
