"""Rational stress test with all nine pair-product couplings per edge."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod, comb, isqrt


def skew():
    # The six features of each triple have only eight possible joint values.
    x = list(product((1, -1), repeat=3))
    rows = [(a, b, c, a*b, a*c, b*c) for a, b, c in x]
    p = [128*w for w in (1, 2, 3, 4, 5, 6, 7, 64)]
    moments = lambda q: [sum(t*y for t, y in zip(q, col)) for col in zip(*rows)]
    exponent = lambda q: prod(t**t for t in q)
    before, base = exponent(p), moments(p)
    worst = 0
    for u in product((1, -1), repeat=6):
        q = [a+16*prod(w)+sum(y*z for y, z in zip(row, u))
             for a, w, row in zip(p, x, rows, strict=True)]
        assert min(q) > 0 and sum(p) == sum(q) == 11776
        assert moments(q) == [t+8*y for t, y in zip(base, u)]
        worst = max(worst, exponent(q))
    # Entropy rises by more than 24 bits divided by the denominator.
    assert worst << 24 < before
    print("64 feature vertices, entropy numerator gain above 24 bits")


@cache
def sums(k):
    return [(2*i-k, F(comb(k, i), 1 << k)) for i in range(k+1)]


def response(s, m):
    # Balanced complete bipartite graph with a fresh third vertex for
    # each edge. Every edge lies in one triangle. Entry weight is -1.
    # Original vertices have degree 2s, added ones have degree two.
    def sign_mean(t, degree):
        return sum(p*((t+v < 0)-(t+v > 0)) for v, p in sums(m*(degree-1)))

    def corr(d, e):
        return sum(p*sign_mean(t, d)*sign_mean(t, e) for t, p in sums(m))

    def absolute(k):
        return sum(p*abs(v) for v, p in sums(k))

    pure = -2*m*m*s*s*(corr(2*s, 2*s)+2*corr(2*s, 2))
    mixed = m*(2*s*absolute(2*s*m)+s*s*absolute(2*m))
    # Enclose the Euclidean row norms with rational bounds.
    def norm(k):
        return F(isqrt(k*10**16), 10**8)

    lo = m*(2*s*norm(2*s*m)+s*s*norm(2*m))
    hi = lo+F(m*(2*s+s*s), 10**8)
    assert pure < 0 and pure**2 <= m*lo**2
    assert 3*mixed**2 >= hi**2
    lam = F(1, 14)
    gain = (2*lam*mixed+lam**2*pure)/(2*(1+lam)**2)
    assert gain > hi/50
    print("part size, active features, pure/mixed, gain per row norm",
          s, m, round(float(pure/mixed), 6), round(float(gain/hi), 6))


if __name__ == "__main__":
    skew()
    for m in (3, 6):
        for s in (1, 2, 11, 31):
            response(s, m)
