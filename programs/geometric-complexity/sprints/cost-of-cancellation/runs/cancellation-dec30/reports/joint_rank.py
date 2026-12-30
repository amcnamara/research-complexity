"""Finite identities in the joint rank note. Run with Python 3."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product


def modes():
    flags, size = range(2), range(3)
    labels = list(product(range(2), flags, size))
    tests = 0
    for a, b in product(flags, repeat=2):
        for bits in product(range(2), repeat=len(size)):
            # Each group has two private copies and a third coordinate
            # assigned to both flags of that side at the same position.
            d = {(s, f, i): int((a, b)[s] == f)*bits[i] for s, f, i in labels}
            x = {}
            for s, f, i in labels:
                for copy in range(2):
                    x[s, f, i, copy] = d[s, f, i]
            for s, i in product(range(2), size):
                x[s, "shared", i] = sum(d[s, f, i] for f in flags)
                assert x[s, "shared", i] == bits[i]
            # Two disjoint sets of price coordinates each see every mode.
            for copy, u, v in product(range(2), flags, flags):
                for i, k in combinations_with_replacement(size, 2):
                    got = x[0, u, i, copy] * x[1, v, k, copy]
                    assert got == ((u, v) == (a, b)) * bits[i] * bits[k]
                    tests += 1
    return tests


def rank(a, rows, cols):
    pivots = {}
    for row in rows:
        v = [Fraction(a[row][c]) for c in cols]
        for j in range(len(v)):
            if v[j] == 0:
                continue
            if j not in pivots:
                pivots[j] = [x/v[j] for x in v]
                break
            v = [x-v[j]*y for x, y in zip(v, pivots[j])]
    return len(pivots)


def crossings():
    n = 5
    indices = range(n)
    tests = 0
    for seed in range(3):
        a = [[((7*i + 11*j + i*j*seed + seed) % 5 - 2) if i > j else 0
              for j in indices] for i in indices]
        for mask in product((0, 1), repeat=n):
            z = []
            for i in indices:
                z.append([a[i][j]+sum(a[i][k]*mask[k]*z[k][j] for k in range(i))
                          for j in indices])
            for size in range(1, n):
                for rows in combinations(indices, size):
                    cols = [i for i in indices if i not in rows]
                    r = rank(a, rows, cols)
                    assert rank(z, rows, cols) == r
                    assert rank(z, [i for i in rows if not mask[i]],
                                [i for i in cols if not mask[i]]) <= r
                    tests += 1
    return tests


if __name__ == "__main__":
    print("mode readings", modes(), "directed cuts", crossings())
