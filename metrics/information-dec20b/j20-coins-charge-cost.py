"""Finite controls for the sum-duration comparison. No apparatus model beyond the note."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import cos, exp, fsum, log, sin


def filter_tests():
    count = 0
    for P in (3, 12, 37):
        # The identities apply to arbitrary finite cosine coefficients.
        a = [j/(2*P) for j in range(1, 15)]
        c = [(-1)**j/j**2 + .01 for j in range(1, 15)]
        Z = fsum(2*b*b*d for b, d in zip(a, c))
        w = [2*b*b*d/Z for b, d in zip(a, c)]
        assert abs(fsum(w)-1) < 1.e-12
        for x in [2**(j/6) for j in range(-30, 121)]:
            lhs = fsum(d*(1-cos(2*b*x)) for b, d in zip(a, c))/(x*x*Z)
            rhs = fsum(y*(sin(b*x)/(b*x))**2 for b, y in zip(a, w))
            assert abs(lhs-rhs) < 1.e-8
            count += 1
    return count


def grid_tests():
    h = 1/200
    r = exp(h/2)
    # These constants test the error allocation conditional on a C^4 fit.
    P = 100
    eta = .0001
    bound = (eta/24+eta+(r*r+1)/P**2)/(1-r**-2)
    assert bound < 1 and h+exp(-9)+4*h < .05
    for k in range(1, 126):
        offset = k/127
        grid = [r**(j+offset) for j in range(-3500, 3501)]
        errors = fsum(eta*x*x/24 if x <= 1 else
                      (eta if x <= P else r*r+1)/x**2 for x in grid)
        assert errors <= bound
        assert sum(1 < x < r for x in grid) == 1
        assert sum(grid) <= grid[-1]/(1-1/r)
    return 125


def survival_tests():
    # Equal-mass point multisets. Compare sorted transport to the survival sum.
    grid = range(5)
    laws = list(combinations_with_replacement(grid, 4))
    count = 0
    for a in laws:
        for b in laws:
            cost = sum(abs(i-j) for i, j in zip(a, b))
            distance = sum(abs(sum(i >= k for i in a)-sum(j >= k for j in b))
                           for k in range(1, 5))
            assert cost == distance
            count += 1
    return count


def mixture_tests():
    def test(x):
        return min(1., abs(2*log(x)))
    for j in range(990, 1011):
        z = F(j, 1000)
        assert F(5, 8)*(z/2)**2+F(3, 8)*(3*z/2)**2 == z*z
        assert test(z) < .03
        assert min(test(z/2), test(3*z/2)) > .77
    return 21


if __name__ == "__main__":
    print("filter", filter_tests(), "grid", grid_tests(), "survival", survival_tests(),
          "jitter", mixture_tests())
