"""Exact columns, antithetic mass splitting and affine lifts, standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def table(n, a, b, k):
    return n-a-b+k, b-k, a-k, k


def counts(n, a, b):
    return range(max(0, a+b-n), min(a, b)+1)


def columns(n, budget):
    """One rational probability column per positive center; rare-cell atoms."""
    for a, b in product(range(n+1), repeat=2):
        for k in counts(n, a, b):
            t = table(n, a, b, k)
            if min(t) <= budget:
                yield t, {t: F(1)}
            if min(t):
                odds = F(t[0]*t[3], t[1]*t[2])
                raw = {table(n, a, b, j): comb(a, j)*comb(n-a, b-j)*odds**j
                       for j in counts(n, a, b)}
                den = sum(raw.values())
                yield t, {u: v/den for u, v in raw.items()}


def anti(raw):
    """Integer overlaps of an interval partition and its reflection."""
    left, right = 0, sum(raw.values())
    i, j = min(raw), max(raw)
    while i <= max(raw):
        h = min(raw[i]-left, right-sum(raw[k] for k in raw if k < j))
        assert h > 0
        yield i, j, h
        left += h
        right -= h
        if left == raw[i]:
            i += 1
            left = 0
        if right == sum(raw[k] for k in raw if k < j):
            j -= 1


def lift(n, a, b, low, high, u, v):
    w = high-low
    frozen = table(n-2*w, a-w, b-w, low)
    assert min(frozen) >= 0
    return ([2*u+v]*w + [2*(1-u)+1-v]*w +
            [i for i, z in enumerate(frozen) for _ in range(z)])


def verify(n, weights):
    total = sum(weights)**n
    out = Counter()
    cases = 0
    for a, b in product(range(n+1), repeat=2):
        raw = {j: comb(n, a)*comb(a, j)*comb(n-a, b-j) *
               prod(x**y for x, y in zip(weights, table(n, a, b, j)))
               for j in counts(n, a, b)}
        m = sum(raw.values())
        center = F(sum(i*v for i, v in raw.items()), m)
        pair = list(anti(raw))
        for q in (0, 1):
            marginal = Counter()
            for point in pair:
                marginal[point[q]] += point[2]
            assert marginal == raw
        assert sum((F((i-j)**2, 4)+(F(i+j, 2)-center)**2)*v
                   for i, j, v in pair) == sum((i-center)**2*v for i, v in raw.items())
        for i, j, v in pair:
            l, h = sorted((i, j))
            corners = []
            for x, y in product(range(2), repeat=2):
                letters = lift(n, a, b, l, h, x, y)
                t = tuple(letters.count(z) for z in range(4))
                assert t == table(n, a, b, h if x == y else l)
                out[t] += F(v, 4)
                corners.append(letters)
                cases += 1
            for cells in zip(*corners):
                for bit in range(2):
                    p, q, r, s = [(z >> bit) & 1 for z in cells]
                    assert p+s == q+r
    assert sum(out.values()) == total
    for t, mass in out.items():
        a, b, k = t[2]+t[3], t[1]+t[3], t[3]
        assert mass == (comb(n, a)*comb(a, k)*comb(n-a, b-k) *
                        prod(x**y for x, y in zip(weights, t)))
    return cases


if __name__ == "__main__":
    ncols = 0
    for n in range(1, 17):
        for t, col in columns(n, 1):
            ncols += 1
            assert sum(col.values()) == 1 and max(col, key=col.get) == t
    print("columns", ncols)
    print("corners", sum(verify(n, weights) for n in range(1, 13)
                         for weights in [(1, 1, 1, 1), (1, 1, 1, 8), (7, 5, 9, 1)]))
    # Without an ordinary activated pair the nonlinear coefficient is even.
    assert all((int(x == y)+x+y) % 2 == 1 for x, y in product(range(2), repeat=2))
    assert sum((-1)**(x*y) for x, y in product(range(2), repeat=2)) == 2
