"""Exact finite checks for (2), including certified Frobenius enclosures."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

# Five edge weights (1,14,1,14,2)/32 give p=1/16, q=15/16.
scale = 10**18


def multinomial(n, a, b, u, v):
    return comb(n, a) * comb(n - a, b) * u**(a + b) * v**(n - a - b)


def counts(n):
    return [(i, j) for i in range(n + 1) for j in range(n + 1 - i)]


def typical(n, u, w):
    # The third (star) count is implicit. Tolerance is exactly 7/64.
    i, j = u
    return max(abs(64 * x - 2 * n * m)
               for x, m in ((i, w), (j, w), (n - i - j, 32 - 2 * w))) <= 7 * n


def audit(n):
    types = counts(n)
    s = {u: multinomial(n, *u, 15, 2) for u in types}
    t = {v: multinomial(n, *v, 1, 30) for v in types}
    T = 32**n
    assert sum(s.values()) == sum(t.values()) == T
    a, b = Counter(), Counter()
    row, col = Counter(), Counter()
    full = bad = 0
    edges = 0
    exceptional = {}
    g, h = {u for u in types if typical(n, u, 15)}, {v for v in types if typical(n, v, 1)}
    for u, v in product(g, h):
        assert u[0] >= v[0] and u[1] >= v[1]
    for u in types:
        i, j = u
        for k in range(i + 1):
            for l in range(j + 1):
                v = k, l
                # Joint counts determine all five edge multiplicities.
                d = (comb(n, i) * comb(n - i, j) * comb(i, k) * comb(j, l)
                     * 14**(i + j - k - l) * 2**(n - i - j))
                row[u] += d
                col[v] += d
                z = (scale * d * d) // (s[u] * t[v])
                full += z
                edges += 1
                if u in g and v in h:
                    a[u] += d
                    b[v] += d
                else:
                    bad += z
                    if n <= 16:
                        exceptional[u, v] = d
    assert row == s and col == t and edges == comb(n + 4, 4)
    core = sum(a.values())
    assert core == sum(b.values()) and 0 < core < T
    # The two parts are disjoint. Evaluate the square of the rank-one
    # term as a product of two sums, then subtract the constant direction.
    core_sq = (sum(F(x*x, s[u]) for u, x in a.items())
               * sum(F(x*x, t[v]) for v, x in b.items()) / core**2)
    new_lo = F(bad, scale) + core_sq - 1
    new_hi = new_lo + F(edges, scale)
    old_lo = F(full, scale) - 1
    assert new_hi < old_lo
    if n <= 16:
        # Reconstruct every matrix entry including the original nonedges.
        jprime = {(u, v): exceptional.get((u, v), 0) + F(a[u]*b[v], core)
                  for u, v in product(types, repeat=2)}
        for u in types:
            assert sum(jprime[u, v] for v in types) == s[u]
            assert sum(jprime[v, u] for v in types) == t[u]
        for (u, v), x in jprime.items():
            assert x >= 0
            assert not x or (v[0] <= u[0] and v[1] <= u[1])
        exact = sum(x*x / (s[u]*t[v]) for (u, v), x in jprime.items()) - 1
        assert new_lo <= exact <= new_hi
    print(f"n={n} edges={edges} typical={len(g)}*{len(h)} "
          f"centered Frobenius squared before~{float(old_lo):.8g} "
          f"after~{float(new_hi):.8g} exact bracket width={edges}/10^18")
    return new_hi


if __name__ == "__main__":
    for size in (8, 16, 24, 32, 48, 64):
        audit(size)
