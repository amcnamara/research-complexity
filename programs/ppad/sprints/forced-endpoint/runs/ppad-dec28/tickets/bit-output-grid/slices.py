"""Finite checks for degree.md. All calculations use integers or fractions."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, prod


def coefficients(values):
    a = list(values)
    n = len(a).bit_length() - 1
    for i in range(n):
        for x in range(1 << n):
            if x & (1 << i):
                a[x] -= a[x ^ (1 << i)]
    return {s: c for s, c in enumerate(a) if c}


def permute(x, i, j):
    if ((x >> i) ^ (x >> j)) & 1:
        return x ^ (1 << i) ^ (1 << j)
    return x


def asymmetric(q):
    # A selector changes the neighbouring gap, with no change to either promise.
    n = 2*q - 1
    rows = [[] for _ in range(n+1)]
    g = []
    for x in range(1 << n):
        s = x.bit_count()
        rows[s].append(x)
        u = (x & 1) * (((x >> 1) ^ (x >> 2)) & 1)
        w = q-s
        g.append(w * (w-u))
        assert 0 <= g[x] <= q*q and (s != q or g[x] == 0)
        # Different points on one slice need different list entries.
        assert any(2*g[x] == a*w*(w+1)+c*w*(w-1) for a, c in [(1, 1), (0, 2)])
    assert len({g[x] for x in rows[q-1]}) == 2 and g[0] == q*q
    a = coefficients(g)
    d = max(s.bit_count() for s in a)
    assert d == 4
    maximal = [s for s in a if all(t == s or s & t != s for t in a)]
    assert len(a) <= len(maximal) * 2**d
    assert sum(F(a[s]**2, 4**s.bit_count()) for s in maximal) <= F(
        sum(y*y for y in g), 1 << n)
    for t, layer in enumerate(rows):
        mu = F(sum(g[x] for x in layer), len(layer))
        assert mu == sum(F(c*comb(t, s.bit_count()), comb(n, s.bit_count()))
                         for s, c in a.items())

    # Find one matching covering every transposition that changes any layer.
    # The asymmetric selector uses only the lowest three bits.
    cover = set()
    for i, j in combinations(range(n), 2):
        if not {i, j} & cover and any(
                g[x] != g[permute(x, i, j)] for x in range(len(g))):
            cover.update([i, j])
    assert {0, 1, 2} <= cover and len(cover) <= 6
    mask = sum(1 << i for i in cover)
    for layer in rows:
        seen = {}
        for x in layer:
            assert seen.setdefault(x & mask, g[x]) == g[x]
            if not x & mask:
                assert g[x] == (q-x.bit_count())**2
    print(f"q={q}: {len(g)} rows, degree {d}, {len(a)} terms, cover {sorted(cover)}")


def interpolation():
    for d in range(1, 14):
        for j in range(1, d+1):
            r = prod(F(i*i, abs(i*i-j*j)) for i in range(1, d+1) if i != j)
            assert r == F(2*factorial(d)**2, factorial(d-j)*factorial(d+j)) <= 2
        for z in (F(0), F(1, 11), F(1, 2), F(1)):
            basis = [prod((z-i*i)/(j*j-i*i) for i in range(d+1) if i != j)
                     for j in range(d+1)]
            assert sum(abs(v) for v in basis[1:]) <= 4*z
            for e in range(d+1):
                assert sum(v*j**(2*e) for j, v in enumerate(basis)) == z**e
    for j in range(1, 12):
        for step in (1, 2, 9):
            delta = sum((-1)**(j-i)*comb(j, i)*comb(step*i, j)
                        for i in range(j+1))
            assert delta == step**j
    print("Square-node interpolation and integer long steps passed")


def exclusion():
    for k in range(1, 21):
        q = 2**k
        for b in range(2*k+1):
            target = 2 * 2**b
            # q(q-1) is the smaller positive summand.
            limit = target // (q*(q-1))
            possible = any(target == a*q*(q+1)+c*q*(q-1)
                           for a in range(limit+1) for c in range(limit-a+1))
            assert possible == (b == 2*k or k == 1)
    assert [w*(w-1)//2 for w in (2, 1, 0, -1)] == [1, 0, 0, 1]
    print("Dyadic exclusion through k=20 and the q=2 exception passed")


def size_checks(k):
    D, d, q, m = k*k//16384, k//64, 2**k, 2**(15*k//16)
    assert 16*(4*D+4*k) < k*(d+1)
    assert m >= max(24*d, 4*d*d)
    assert m//(3*d) >= d and 4*d*(m//(3*d)) >= m
    mu = 128*d**4*(q//m)**2
    exceptional = (2*d+1)*8*d*576**d*mu**2
    assert 4*exceptional < m
    assert m**3 > (8*d)**3*q**2
    B = 64*(q//m)**2
    assert (B+1)**2*max(D, 2) < m//3-1
    print(f"k={k}: restriction, matching, long-step and list inequalities passed")


if __name__ == "__main__":
    for q in (4, 8):
        asymmetric(q)
    interpolation()
    exclusion()
    for k in (8192, 16384, 32768):
        size_checks(k)
