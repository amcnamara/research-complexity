"""Exact integer checks and sampling-free small-scale tests for the two orbits."""
from fractions import Fraction as F
from itertools import product
from math import comb, log2


def check_constants():
    assert 4**4 * 50**4 < 27**4 * 5**5
    assert 77**8 < 2**5 * 50**8
    assert 32**20 < 2 * 31**20
    assert (9**3)*3*2**4 < 3**4 * 4**3 * 8
    assert 3**8 < 2**5 * 2**8
    assert F(517, 160)-F(19, 6) == F(31, 480)


def splits():
    cases = 0
    for n in range(1, 121):
        l = n//2
        for a in range(n+1):
            for k in range(max(0, l-n+a), min(l, a)+1):
                h = min(a, k+k//4)
                assert k <= h <= a
                assert n+96*h+120*(l-k) <= 61*n
                # A volume bound, with polynomial rounding slack.
                assert comb(a, k)**8 <= (comb(h, k)*(a+1)**2)**8 * 2**(5*a)
                cases += 1
    return cases


def flags():
    # Compare two-product laws for active B sites to the proposal Bernoulli(1/3).
    cases = 0
    for b in range(9):
        for s in product(range(2), repeat=b):
            total = F(0)
            ratios = {}
            for z in product(range(2), repeat=b):
                p = F(1)
                q = F(1)
                for si, zi in zip(s, z):
                    p *= (F(3, 4) if zi else F(1, 4)) if si else int(not zi)
                    q *= F(1, 3) if zi else F(2, 3)
                total += p
                if p:
                    ratios[p/q] = p+ratios.get(p/q, F(0))
                    assert all(zi <= si for si, zi in zip(s, z))
            assert total == 1
            # Rational certificate for the mean log ratio.
            power = 4**sum(s)
            bound = F(1)
            for ratio, mass in ratios.items():
                assert (mass*power).denominator == 1
                bound *= ratio**int(mass*power)
            assert bound <= F(3, 2)**(b*power)
            cases += 1
    return cases


def predictor():
    # Joint distributions of S and the three-valued statistic.
    # Compare cross-entropy and the exact entropy of its posterior.
    def H(x):
        return -x*log2(x) if x else 0.0

    count = 0
    for j in range(101):
        for k in range(j+1):
            d, e = F(j, 100), F(k, 100)
            yes = [F(3, 4), F(1, 4), 0]
            no = [e, d-e, 1-d]
            equiv = sum(H(x/2)+H(y/2)-H((x+y)/2) for x, y in zip(yes, no))
            upper = (.75*log2(32/31)+.25+d+4*e)/2
            assert equiv <= upper + 1e-10
            f = 12*(1+d)+60*(F(3, 4)+e)
            assert 1-equiv+f/24 >= 517/160 - 1e-10
            count += 1
    return count


if __name__ == "__main__":
    check_constants()
    print("Word splits:", splits())
    print("Mask laws:", flags())
    print("Posteriors:", predictor())
