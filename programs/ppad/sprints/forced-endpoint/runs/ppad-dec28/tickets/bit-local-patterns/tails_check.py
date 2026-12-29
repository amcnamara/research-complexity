"""Exact coefficient tests for tail moments and normalization."""

from fractions import Fraction as Q
from math import comb, factorial, prod


def gaussian(d):
    return prod(range(1, 2*d, 2))


def coefficients():
    count = 0
    for n in range(1, 19):
        # Value for each particular square-free sign support of size a
        # in the expansion of the power of a sum of n signs.
        c = [1]+[0]*n
        for step in range(1, 33):
            c = [a*(c[a-1] if a > 0 else 0)
                 + (n-a)*(c[a+1] if a < n else 0) for a in range(n+1)]
            assert sum(comb(n, a)*v for a, v in enumerate(c)) == n**step
            if step % 2:
                continue
            d = step//2
            total = n**d * gaussian(d)
            assert (n-d*d)*total <= n*c[0] <= n*total
            for a in range(1, n+1):
                if a % 2:
                    assert c[a] == 0
                else:
                    assert c[a] * n**(a//2) <= total * step**a
                count += 1
    return count


def normalization():
    # Common polynomial on all sizes. Bound the true exponential
    # between successive rational Taylor partial sums.
    count = 0
    for R in range(1, 7):
        J = 10*R
        for m in (11, 21, 31, 41):
            v = Q(R, 2*m)
            for j in range(m+1):
                terms = [(-v*j)**a / factorial(a) for a in range(J+2)]
                p = sum(terms[:-1])
                low = sum(terms)
                assert 0 < low <= p
                assert (p-low)*5**J < 1
                count += 1
    return count


def truncated_counts():
    # The aggregated coefficient for T uses exactly T new marks.
    count = 0
    for n in range(1, 9):
        for fixed in range(n+1):
            free = (1 << n)-(1 << fixed)
            slots = {a: ((13*a+5) % 7)-3 for a in range(1 << n)}
            grouped = {}
            for a, val in slots.items():
                grouped[a & free] = grouped.get(a & free, 0)+val
            for y in range(0, 1 << n, 1 << fixed):
                for cutoff in range(n-fixed+1):
                    direct = sum(val for a, val in slots.items()
                                 if a & free & ~y == 0 and
                                 (a & free).bit_count() <= cutoff)
                    collected = sum(val for a, val in grouped.items()
                                    if a & ~y == 0 and a.bit_count() <= cutoff)
                    assert direct == collected
                    count += 1
    return count


def moments():
    count = 0
    for h in range(1, 400):
        assert gaussian(h) >= factorial(h)
        assert gaussian(2*h) <= 4**h*gaussian(h)**2
        for u in range(1, 9):
            if h >= 24*u*u:
                assert 2*(2*u)**(2*h) <= gaussian(h)
                count += 1
    return count


if __name__ == "__main__":
    print("relative coefficients", coefficients())
    print("Taylor comparisons", normalization())
    print("collected supports", truncated_counts())
    print("tilted moments", moments())
