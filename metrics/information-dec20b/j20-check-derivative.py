"""Exact controls for a globally selected degree-one array, q=1/5."""
from fractions import Fraction as F
from itertools import product
from math import prod


def signs(n):
    return product((-1, 1), repeat=n)


def coefficients(d):
    # z_i = 2 zeta_i is 1 with probability 4/5 and -4 otherwise.
    n = len(d)
    acc = [0] * n
    absolute = total = 0
    for z in product((1, -4), repeat=n):
        mass = 4 ** z.count(1)
        inner = sum(a * b for a, b in zip(z, d))
        g2 = (inner > 0) - (inner < 0)
        for i, u in enumerate(z):
            acc[i] += mass * g2 * u
        total += mass
        absolute += mass * abs(inner)
    assert total == 5**n
    assert all(n * c == a * absolute for c, a in zip(acc, d))
    return F(absolute, 4 * n * total)


def verify(m):
    n = 2*m
    cache = {}
    signed = [[0, 0] for _ in range(n)]
    for x in signs(n):
        r = tuple(a*b for a, b in zip(x, x[m:]))
        t = tuple(prod(r)*b for b in r)
        d = t + tuple(-a for a in t)
        if t not in cache:
            cache[t] = coefficients(d)
        # Orthogonality to each own-site indicator and pair factorization.
        for i, a in enumerate(x):
            signed[i][int(a > 0)] += a*d[i]
            assert d[i]*a == prod(r)*x[(i+m) % n]*(1 if i < m else -1)
        # An exceptional report putting Z_i=X_i*d_i with probability 1/sqrt(n)
        # contributes 25 sqrt(n)/4 to the second moment of the sign-weighted score.
        score = sum(a*b*2*(a*b-F(3, 5)*a)/F(4, 5) for a, b in zip(x, d))
        assert score == F(5*n, 2)
    assert not any(map(any, signed))
    assert len(cache) == 2**m and len(set(cache.values())) == 1
    lam = next(iter(cache.values()))
    assert 0 < n*lam**2 <= F(1, 4)
    print(n, "sites", len(cache), "balanced arrays", 2**n, "words", "lambda", lam)


if __name__ == "__main__":
    for length in (2, 4):
        verify(length)
