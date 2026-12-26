"""Exhaustive small graph checks and a direct expansion of the proxy integrals."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb, factorial, perm


def matching(V, adj):
    if not V:
        return ()
    x = min(V)
    best = matching(V-{x}, adj)
    for y in V & adj[x]:
        alt = ((x, y),) + matching(V-{x, y}, adj)
        if len(alt) > len(best):
            best = alt
    return best


def split(n, mask):
    V = set(range(n))
    adj = [set() for _ in V]
    for j, (u, v) in enumerate(combinations(range(n), 2)):
        if mask >> j & 1:
            adj[u].add(v)
            adj[v].add(u)
    edges = matching(V, adj)
    U = V-{u for e in edges for u in e}
    core, exceptional = set(), set()
    for x, y in edges:
        if not adj[x] & U:
            x, y = y, x
        core.add(x)
        exceptional.add(y)
        if adj[y] & U:
            assert (adj[y] & U) == (adj[x] & U) and len(adj[y] & U) == 1
            exceptional.update(adj[y] & U)
    assert len(core) == len(edges) and len(exceptional) <= 2*len(edges)
    assert core.isdisjoint(exceptional)
    assert all(adj[v] <= core for v in V-core-exceptional)
    return len(core), len(exceptional)


@cache
def basis(h, i):
    """Coefficients of x^h times the i-th grid Lagrange polynomial at 1/x."""
    p = [F(1)]
    for l in range(h+1):
        if l == i:
            continue
        out = [F(0)]*(len(p)+1)
        for j, a in enumerate(p):
            out[j] += a*F(h, i-l)
            out[j+1] -= a*F(l, i-l)
        p = out
    return tuple(p)


@cache
def grid(d, h, j, u):
    if j == -1:
        return (F(0),)*h+(F(u == 0),)
    def integrate(power):
        return F((-1)**u*factorial(j+u)*factorial(d-j-1+power),
                 factorial(j)*factorial(d+u+power))
    moments = [integrate(p) for p in range(h+1)]
    return tuple(sum(x*y for x, y in zip(basis(h, i), moments)) for i in range(h+1))


@cache
def value(d, h, j, u, r):
    return sum(w*F(i, h)**r for i, w in enumerate(grid(d, h, j, u)))


def count_test(n, c, h):
    m, s, d = 2*n, n-c-h, n+c
    checked = bad = corrected = 0
    for r in range(m+1):
        def coeff(j, u):
            return value(d, h, j, u, r)
        def remainder(j, u):
            val = coeff(j-1, u) - (d+h-j+u-r)*coeff(j, u)
            if u:
                val -= u*coeff(j, u-1)
            if r <= h:
                assert val == 0
            return val
        for z in range(s+1):
            b = d+h+z-r
            g = [sum(comb(z, u)*coeff(j, u) for u in range(z+1)) for j in range(c+1)]
            rem = [sum(comb(z, u)*remainder(j, u) for u in range(z+1))
                   for j in range(c+1)]
            if r <= h:
                assert all(x == F(1, perm(b, j+1)) for j, x in enumerate(g))
            for a in range(m+1):
                # Include even count tuples which need not be board-realizable.
                main = perm(a, c+1)*g[c]+(b-a)*sum(perm(a, j)*g[j] for j in range(c+1))
                rest = sum(perm(a, j)*rem[j] for j in range(c+1))
                assert main+rest == 1
                checked += 1
                bad += b < c+1
                corrected += rest != 0
    return checked, bad, corrected


if __name__ == "__main__":
    totals = [0, 0, 0]
    for n in range(1, 7):
        types = Counter(split(n, mask) for mask in range(1 << comb(n, 2)))
        print(f"n={n} graphs={sum(types.values())} distinct splits={len(types)}")
        for c, h in types:
            if h:
                totals = [a+b for a, b in zip(totals, count_test(n, c, h))]
    print("Count tuples, unsafe denominators, nonzero corrections", totals)
