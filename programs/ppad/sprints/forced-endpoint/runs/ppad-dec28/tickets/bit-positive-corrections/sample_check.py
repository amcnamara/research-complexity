"""Exact finite identities for sample.md and the elementary symmetric tilt."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, prod


def coeffs(xs):
    a = [1]
    for x in xs:
        a = [u+x*v for u, v in zip(a+[0], [0]+a)]
    return a


def coefficients():
    count = 0
    for n in range(1, 11):
        for bits in product((-1, 1), repeat=n):
            a = coeffs(bits)
            plus = bits.count(1)
            minus = n-plus
            for r, z in enumerate(a):
                assert z == sum((-1)**j*comb(minus, j)*comb(plus, r-j)
                                for j in range(r+1))
                assert z == sum(prod(s) for s in combinations(bits, r))
                count += 1
            # On a circle of radius 2, pair opposite factors before bounding.
            assert sum(abs(z)*2**r for r, z in enumerate(a)) <= (
                5**min(plus, minus)*3**abs(plus-minus))
    return count


def overlaps():
    tests = 0
    # All sizes through eight signs in the union, all possible intersections.
    for n in range(1, 9):
        tables = [(x, coeffs(x)) for x in product((-1, 1), repeat=n)]
        for a, b in product(range(1, n+1), repeat=2):
            c = a+b-n
            if c < 0:
                continue
            values = [[0]*(b+1) for _ in range(a+1)]
            for xs, _ in tables:
                left, right = coeffs(xs[:a]), coeffs(xs[n-b:])
                for i, x in enumerate(left):
                    for j, y in enumerate(right):
                        values[i][j] += x*y
            for i, j in product(range(a+1), range(b+1)):
                assert values[i][j] == (2**n*comb(c, i) if i == j else 0)
                if i == j:
                    assert comb(c, i)**2*(a*b)**i <= (c*c)**i*comb(a, i)*comb(b, i)
                    assert comb(a, i)*factorial(i) <= a**i
                tests += 1
    return tests


def moments():
    tests = 0
    for n in range(1, 13):
        for v in range(1, 10):
            # Count pairings and compute the Walsh expansion by correlation
            # with each elementary symmetric polynomial.
            m = [0]*(n+1)
            total = 0
            for i in range(n+1):
                z = (2*i-n)**(2*v)
                w = comb(n, i)
                total += w*z*z
                for r, c in enumerate(coeffs([1]*i+[-1]*(n-i))):
                    m[r] += w*c*z
            assert total <= (4*v*n)**(2*v)*2**n
            assert sum(Q(x*x, comb(n, r)) for r, x in enumerate(m)) == total*2**n
            assert all(x == 0 for r, x in enumerate(m) if r > 2*v or r % 2)
            tests += 1
    return tests


def boxes():
    tests = 0
    endpoints = (Q(1, 5), Q(4, 5))
    for n in range(1, 6):
        points = list(product((0, 1), repeat=n))
        values = [sum(coeffs([2*i-1 for i in x])[1:]) for x in points]
        def mean(ps):
            return sum(v*prod(p if i else 1-p for i, p in zip(x, ps))
                       for x, v in zip(points, values))
        exts = list(map(mean, product(endpoints, repeat=n)))
        for p in product((Q(1, 4), Q(2, 5), Q(3, 4)), repeat=n):
            assert min(exts) <= mean(p) <= max(exts)
            tests += 1
    return tests


if __name__ == "__main__":
    print("symmetric coefficients", coefficients(), "overlap entries", overlaps())
    print("even moment expansions", moments(), "product laws", boxes())
