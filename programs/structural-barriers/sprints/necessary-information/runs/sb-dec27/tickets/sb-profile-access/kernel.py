"""Exact integer checks of the local polynomial, with no spectral library."""

from math import comb, isqrt
from itertools import product

from profile import table, active, mask, a, m


def clipped_transform(n, top, d):
    # (n+top)^j T_j((2H+n-top)/(n+top)) e_0 as radial values.
    def step(v, r, x, y):
        v = v+[0, 0]
        return [x*((n-top)*v[i]+2*(i*v[i-1]+(n-i)*v[i+1]))
                - y*(r[i] if i < len(r) else 0)
                for i in range(len(v)-1)]

    older, current = [], [1]
    for j in range(d):
        factor = 1 if j == 0 else 2
        older, current = current, step(current, older, factor, (n+top)**2)
    return current


def radial_gram(n, v):
    d = len(v)-1
    assert 2*d <= n
    # Inner products with the translate by the first j bits. Count the
    # occupied positions i in those j and u in the other n-j.
    return [
        sum(comb(j, i)*comb(n-j, u)*v[i+u]*v[j-i+u]
            for i in range(max(j-d, 0), min(j, d)+1)
            for u in range(min(d-i, d-j+i, n-j)+1))
        for j in range(2*d+1)
    ]


def test_large(n, d):
    top = isqrt(n)//4
    assert n == (4*top)**2
    v = clipped_transform(n, top, d)
    sq = [comb(n, i)*x*x for i, x in enumerate(v)]
    norm = sum(sq)
    assert sum(i*x for i, x in enumerate(sq)) <= d*norm
    assert norm >= n**10*(n+top)**(2*d)
    if d <= 48:
        gram = radial_gram(n, v)
        assert gram[0] == norm
        assert all(n*q*q <= 4*d*norm*norm for q in gram[1:])
    print("n, top, degree, bits in integral lower bound on normalization",
          n, top, d, (norm//(n+top)**(2*d)).bit_length())


def test_small():
    # With six digits and two sampled positions the highest possible
    # adjacency eigenvalue of a difference is two.
    top, d = 2, 2
    v = clipped_transform(a, top, d)
    u = radial_gram(a, v)+[0]*(a-2*d)
    Q = [[v[t] if (t := (x ^ y).bit_count()) <= d else 0 for y in range(m)]
         for x in range(m)]
    K = [[sum(s*t for s, t in zip(p, q)) for p in Q] for q in Q]
    assert all(K[x][y] == u[(x ^ y).bit_count()] for x in range(m) for y in range(m))
    first = table((0, 0, 0, 0), True)
    count = nonzero = 0
    for which in product(range(3), repeat=4):
        second = table(which, True)
        # Include a repeated position and order both directions.
        for i, j in product((0, 4, 5), repeat=2):
            for pattern in range(4):
                def indicator(T, x):
                    row = mask(T, x)
                    return int(((row >> i) & 1)+2*((row >> j) & 1) == pattern)
                diff = [indicator(first, x)-indicator(second, x) for x in range(m)]
                count += 1
                if not any(diff):
                    continue
                nonzero += 1
                assert all(sum(z*(-1)**((x & S).bit_count()) for x, z in enumerate(diff)) == 0
                           for S in [0]+[1 << b for b in range(a)])
                result = [sum(s*t for s, t in zip(r, diff)) for r in K]
                assert sum(s*s for s in result) <= (a+top)**(4*d)*sum(z*z for z in diff)
    print("raw radial kernel, tests, nonzero differences", u, count, nonzero)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    test_small()
    for params in ((256, 42), (1024, 80), (4096, 140), (65536, 384)):
        test_large(*params)
