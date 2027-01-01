"""Finite arithmetic checks for the power test. No rank computation."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def mass_test():
    checked = 0
    for n in range(2, 8):
        for v in combinations_with_replacement((F(i, 2) for i in range(2*n-1)), n):
            if v[-2] * v[-1] <= 1:
                assert sum(v) <= n
                checked += 1
    return checked


def loss(mask, selected):
    j = len(mask & selected)
    return (j-1)*(j-2) // 2


def check_model(d):
    a, b = {0, 2, 3}, {1, 2, 3}
    words = [{1}, {0}]
    entries = []
    for first, second in [(a, b), (b, a)]:
        for word in words:
            entries.append((loss(first, word) + d * loss(second, word))/(1+d))
    assert entries == [x/(1+d) for x in [1, d, d, 1]]


def ratio_test():
    checked = 0
    for d in (F(1, 2), F(1, 4), F(3, 4), F(15, 16)):
        check_model(d)
        for degree in (2, 4, 6, 8):
            def terms(z):
                x, y, w, v = z
                return (x*v)**(degree//2), (y/d)**degree + (w/d)**degree
            assert terms([1, d, d, 1]) == (1, 2)
            for a, b, c, e in product(range(6), repeat=4):
                f, g = terms([a*c, a*e, b*c, b*e])
                assert 2*f <= d**degree*g
                checked += 1
            # Output price when the diagonal range condition is in force.
            # Equality among the small comparisons at the all-ones input.
            for A in (2, 8, 32):
                f, g = terms([1, 1, 1, 1])
                target, comparison = 1 + F(A, 2), 1 + A*f/g
                assert comparison == 1 + A*d**degree/2
                assert 1 < target/comparison < d**(-degree)
    return checked


if __name__ == "__main__":
    print("feasible diagonal lists", mass_test(), "rank-one power tests", ratio_test())
