"""Small exact checks of the product control and the real-rank filter lemma."""
from fractions import Fraction as F
from math import prod


def count(n, m, k):
    return prod((2**n - 2**i)*(2**m - 2**i) for i in range(k)) // prod(
        2**k - 2**i for i in range(k))


def rank(n, m, x):
    basis = {}
    for i in range(n):
        w = (x >> (i*m)) & ((1 << m)-1)
        while w:
            at = w.bit_length()-1
            if at not in basis:
                basis[at] = w
                break
            w ^= basis[at]
    return len(basis)


def sign(x):
    return 1-2*(x.bit_count() % 2)


def interpolate(x, vals, off=0):
    return sum(v*prod(F(x - 2**(i+off), 2**(k+off)-2**(i+off))
                      for i in range(len(vals)) if i != k)
               for k, v in enumerate(vals))


def small(n, m):
    N = 1 << (n*m)
    orbit = [[] for _ in range(n+1)]
    for a in range(N):
        orbit[rank(n, m, a)].append(a)
    assert [len(g) for g in orbit] == [count(n, m, i) for i in range(n+1)]
    powers = [0]*N
    for v in range(1 << n):
        for w in range(1 << m):
            vw = sum((w << (m*i)) for i in range(n) if (v >> i) & 1)
            for a in range(N):
                powers[a] += sign(a & vw)
    for k, g in enumerate(orbit):
        assert {powers[a] for a in g} == {1 << (m+n-k)}
    for k, g in enumerate(orbit):
        vals = []
        for inputs in reversed(orbit):
            sums = {sum(sign(x & a) for x in g) for a in inputs}
            assert len(sums) == 1
            vals.append(F(sums.pop(), len(g)))
        assert all(interpolate(2**j, vals[:k+1]) == t for j, t in enumerate(vals))
    return N


def costs(n, L):
    a = 3*L
    p = [F(count(n, n+a, n-j), 1 << (n*(n+a))) for j in range(n+1)]
    assert sum(p) == 1
    Z = sum(q*2**(2*L*j) for j, q in enumerate(p))
    R = [F(2**(2*L*j), Z) for j in range(n+1)]
    tv = sum(q*abs(r-1) for q, r in zip(p, R, strict=True))/2
    second = sum(q*(r-1)**2 for q, r in zip(p, R, strict=True))
    assert 1 < Z < 1+F(4, 1 << L)
    assert p[1] >= F(1, 2**(a+2))
    assert tv < F(4, 1 << L)
    assert second > F(1 << L, 64)
    return float(tv), float(second)


if __name__ == "__main__":
    print("Matrices", sum(small(*nm) for nm in [(2, 2), (2, 3), (3, 3), (3, 4)]))
    for t in [3, 5, 10, 20, 40]:
        pts = [2**(t+j) for j in range(t+1)]
        norm = sum(abs(prod(F(2-y, x-y) for y in pts if x != y) -
                       prod(F(1-y, x-y) for y in pts if x != y)) for x in pts)
        assert norm < F(32, 2**t)
    for L in [4, 8, 12, 16]:
        print("power", L, costs(40, L))
