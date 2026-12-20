"""Rational projection identity for anonymous categorical records."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod


def arrays(d):
    # Signed box differences. No common maximizer is assumed.
    directions = [(3, -3, 0, 0), (0, 2, -2, 0), (0, 0, 4, -4),
                  (1, -2, 4, -3), (2, 0, 1, -3)]
    lists = ([], [])
    for mask in product((-1, 1), repeat=d+1):
        row = tuple(18+sum(s*x[j] for s, x in zip(mask, directions)) for j in range(4))
        assert min(row) > 0 and sum(row) == 72
        lists[int(prod(mask) > 0)].append(row)
    assert all(not all(x[j] == max(x) for x in lists[0]+lists[1]) for j in range(4))
    return lists


def extend(hist, row):
    out = defaultdict(int)
    for counts, mass in hist.items():
        for j, a in enumerate(row):
            idx = list(counts)
            idx[j] += 1
            out[tuple(idx)] += a*mass
    return out


def histogram(rows):
    out = {(0, 0, 0, 0): 1}
    for x in rows:
        out = extend(out, x)
    return out


def project(hist, n):
    # Omit a uniformly random letter among the current n.
    out = defaultdict(int)
    for counts, mass in hist.items():
        for j, a in enumerate(counts):
            if a:
                idx = list(counts)
                idx[j] -= 1
                out[tuple(idx)] += a*mass
    return out


def energy(a, b, n):
    assert sum(a.values()) == sum(b.values())
    raw = sum((a[x]-b[x])**2 * prod(factorial(t) for t in x) for x in a)
    return F(raw*4**n, factorial(n)*sum(a.values())**2)


def run(d):
    left, right = arrays(d)
    size = len(left)
    a, b = histogram(left), histogram(right)
    x, y = a, b
    moments = {}
    for r in range(size, -1, -1):
        moments[r] = energy(x, y, r)
        if r <= d:
            assert moments[r] == 0
        x, y = project(x, r), project(y, r)
    assert moments[d+1] > 0
    for n in range(size, 2*size+4):
        predicted = sum(comb(size, r)*comb(n-size, size-r)*moments[r]
                        for r in range(d+1, size+1))/comb(n, size)
        assert predicted == energy(a, b, n)
        assert predicted <= max(moments.values())*F(comb(size, d+1)**2, comb(n, d+1))
        a, b = extend(a, (1,)*4), extend(b, (1,)*4)
    return size+4


if __name__ == "__main__":
    print("projection identities", sum(run(d) for d in range(1, 5)))
