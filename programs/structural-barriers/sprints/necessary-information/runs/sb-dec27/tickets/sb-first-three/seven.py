"""Exact seven-label obstruction, using integers only."""

from fractions import Fraction as F
from math import comb


def multiply(poly, a, b):
    """Multiply by a + b*t, constant coefficient first."""
    return [a*x + b*y for x, y in zip(poly + [0], [0] + poly)]


def coefficients(left, right, first):
    # x = (left + right*t) / (80*(1+t)).
    # Clear denominators by multiplying (1/35 - x/40 - gain) by
    # 7 * 80**5 * (1+t)**5.
    assert 12*(first-1) <= left < right <= 12*first
    base = [80**5//5 - (7*80**4//40)*s for s in (left, right)]
    for _ in range(4):
        base = multiply(base, 1, 1)
    for k in range(first, 5):
        term = [7*comb(4, k)*(12*k - s) for s in (left, right)]
        for _ in range(k):
            term = multiply(term, left, right)
        for _ in range(4-k):
            term = multiply(term, 80-left, 80-right)
        base = [a-b for a, b in zip(base, term)]
    return base


def gain(x):
    return sum(comb(4, k)*x**k*(1-x)**(4-k)*max(0, F(3*k, 20)-x) for k in range(5))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    points = [0, 6, 9, 12, 18, 24, 36, 48]
    for a, b, j in zip(points, points[1:], (1, 1, 1, 2, 2, 3, 4)):
        cs = coefficients(a, b, j)
        assert len(cs) == 6 and min(cs) > 0
        # Six distinct arguments independently identify the degree-five polynomial.
        for t in range(6):
            x = F(a+b*t, 80*(1+t))
            direct = 7*80**5*(1+t)**5*(F(1, 35) - x/40 - gain(x))
            assert sum(c*t**i for i, c in enumerate(cs)) == direct
        print(a, b, j, min(cs))
    assert F(points[-1], 80) == F(3, 5)
    assert F(1, 40) < F(1, 35)
    assert 7*F(1, 35) - F(1, 40) == F(7, 40) < F(8, 45)
