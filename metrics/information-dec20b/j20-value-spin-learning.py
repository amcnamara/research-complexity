"""Exact row geometry, Gaussian-split scales and adverse TV-center controls."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def inner(x, y):
    return sum(a*b for a, b in zip(x, y))


def geometry(n):
    d = comb(n, 3)
    words = list(product((1, -1), repeat=n))
    rows = [tuple(prod(x[i] for i in e) for e in combinations(range(n), 3))
            for x in words]
    basis = []
    checks = 0
    for j in range(d//20+1):
        norms = [d - sum(F(inner(y, u)**2, inner(u, u)) for u in basis)
                 for y in rows]
        assert sum(norms) == (d-j)*len(words)
        high = [x for x, s in zip(words, norms) if 100*s >= 81*d]
        low = [x for x, s in zip(words, norms) if 100*s < d]
        assert 2*len(high) >= len(words)
        for x in low:
            assert min(sum(a != b for a, b in zip(x, y)) for y in high)*20 >= n
        checks += len(words)
        row = rows[norms.index(max(norms))]
        for u in basis:
            row = tuple(inner(u, u)*a-inner(row, u)*b for a, b in zip(row, u))
        assert all(inner(row, u) == 0 for u in basis)
        basis.append(row)
    return checks


def centers():
    # A sparse score whose Gibbs weights are powers of two.
    n = 6
    raw = [2**(2+prod(x[:3])+prod(x[3:])) for x in product((1, -1), repeat=n)]
    p = [F(v, sum(raw)) for v in raw]
    passed = holes = both = 0
    for i, j in product(range(len(p)), repeat=2):
        if i == j or p[i] > F(1, 8):
            continue
        for scale in (F(1), F(2, 3)):
            q = p.copy()
            q[i] -= scale*p[i]
            q[j] += scale*p[i]
            tv = sum(abs(a-b) for a, b in zip(p, q))/2
            low = sum(b for a, b in zip(p, q) if 2*a < b)
            high = sum(b for a, b in zip(p, q) if a > 2*b)
            assert low <= 2*tv and high <= tv and tv <= F(1, 8)
            passed += 1
            holes += q[i] == 0
            both += bool(high and low)
    assert holes and both
    return passed, holes, both


def scales():
    count = 0
    for z in range(4, 11):
        beta = F(1, 2**z)
        n = 2**(24+2*z)
        v = beta**2 * comb(n, 3)/n**2
        sig2 = 1024**2/v
        assert 0 < sig2 < 1 and sig2*v == 1024**2
        assert 2*v < F(n, 768)
        assert F(40, 2*1024) < F(1, 32)
        count += 1
    return count


if __name__ == "__main__":
    print("projection rows", sum(geometry(n) for n in range(5, 9)))
    print("centers, holes, both bad ratios", centers())
    print("residual scales", scales())
