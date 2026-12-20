"""Separate selection in a degraded chain. Python 3.13, standard library."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import fsum, log2, prod


def ln_bounds(p):
    """Range reduction, then a rational geometric bound on the odd series."""
    assert 0 < p <= 1

    def unit(x):
        assert 1 <= x <= 2
        z = (x-1)/(x+1)
        lo = sum(2*z**j/j for j in range(1, 26, 2))
        return lo, lo + 2*z**27/(27*(1-z*z))

    k = 0
    while p < 1:
        k += 1
        p *= 2
    a, b = unit(p)
    c, d = unit(Q(2))
    return a-k*d, b-k*c


def entropy_bounds(p):
    lo, hi = Q(0), Q(0)
    a, b = ln_bounds(Q(1, 2))
    for u in (p, 1-p):
        if u:
            l, r = ln_bounds(u)
            lo += u*r/a
            hi += u*l/b
    return (lo, hi)


def cost(a, g, w):
    lo, hi = entropy_bounds(w)
    lo, hi = -hi/2, -lo/2
    for x, y in ((a, g), (1-a, 1-g)):
        if x+y:
            l, r = entropy_bounds((x+w*y)/(x+y))
            lo += (x+y)*l/2
            hi += (x+y)*r/2
    return lo, hi


def two_tests():
    """a4d53e6ad test points. Signed lower bound uses outward endpoints."""
    m, tn, f = 100000, 101800, 51004
    a, g = Q(1, 1000), Q(1, 3)
    d = Q(2*f-m, m)
    e = (2*f-m*a-tn*(1-a))/(m*g)
    assert d == Q('0.02008') and e == Q('0.006294')
    lo = cost(Q(1), Q(1), d)[0]-cost(a, g, d)[1]+cost(a, g, e)[0]
    hi = cost(Q(1), Q(1), d)[1]-cost(a, g, d)[0]+cost(a, g, e)[1]
    assert Q('0.96126962') < lo <= hi < Q('0.96126963')
    print("Certified two-test price in (0.96126962, 0.96126963)")


def entropy(rows, fields):
    dist = defaultdict(Q)
    for row, mass in rows:
        dist[tuple(row[i] for i in fields)] += mass
    return -fsum(p*log2(p) for p in dist.values() if p)


def info(rows, x, y, z):
    return (entropy(rows, x+z)+entropy(rows, y+z)
            -entropy(rows, z)-entropy(rows, x+y+z))


def selected_chain():
    """Two independent or mutually exclusive tests, one stochastic first word."""
    original = []
    for s, fine, coarse, j in product(range(2), repeat=4):
        a = Q(1 if s else 3, 4)
        b = Q(fine, 2)
        c = Q(5 if s else 1, 7)
        mass = (a if fine else 1-a)*(b if coarse else 1-b)*(c if j else 1-c)/2
        if mass:
            original.append(((s, fine, coarse, j), mass))
    r = info(original, [0], [3], [])
    levels = [([1], [2]), ([0], [1])]
    increments = [info(original, x, [3], y) for x, y in levels]
    assert abs(r-sum(increments)-info(original, [2], [3], [])) < 1e-12
    count = 0
    for mask in range(1, 2**len(original)-1):
        scaled = 0
        for j, (x, y) in enumerate(levels):
            selected = [(row, p) for i, (row, p) in enumerate(original)
                        if mask >> i & 1 == j]
            a = sum(p for _, p in selected)
            q = [(row, p/a) for row, p in selected]
            value = a*info(q, x, [3], y)
            assert value <= increments[j]+entropy([((0,), a), ((1,), 1-a)], [0])+1e-12
            scaled += value
        assert scaled <= r+2+1e-12
        count += 1
    print(count, "disjoint acceptance pairs")


def concealment():
    """Condition a product reference on a joint event, then observe noisy sites."""
    count = 0
    n = 3
    xs = list(product(range(2), repeat=n))
    for delta in (Q(1, 4), Q(1, 2), Q(3, 4)):
        for mask in range(1, 2**len(xs)):
            support = [x for i, x in enumerate(xs) if mask >> i & 1]
            d = log2(len(xs)/len(support))
            rows = []
            for x, v in product(support, xs):
                mass = prod(delta/2 if a != b else 1-delta/2
                            for a, b in zip(x, v))/len(support)
                rows.append((x+v, mass))
            assert sum(p for _, p in rows) == 1
            total = 0
            for i in range(n):
                context = [n+j for j in range(n) if j != i]
                total += 1-entropy(rows, [i]+context)+entropy(rows, context)
            assert -1e-10 < total and delta*total <= d+1e-10
            count += 1
    print(count, "noisy conditional divergence tests")
    # Under even parity at length n, the remaining bit is fixed given
    # all others. With refresh its posterior bias magnitude is (1-delta)^(n-1).
    for n in (2, 8, 64, 1024):
        assert n > 1
        for delta in (Q(1, 2), Q(1, n), Q(1, 4*n)):
            p = (1-(1-delta)**(n-1))/2
            h = -float(p)*log2(p)-float(1-p)*log2(1-p)
            assert delta*n*(1-h) < 1
    print("Noiseless parity charges n for one flag bit. Refresh checks through n=1024.")


if __name__ == '__main__':
    two_tests()
    selected_chain()
    concealment()
