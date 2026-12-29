"""Exact controls for the tie-mass loss and the two centered tails."""

from fractions import Fraction as F
from itertools import product
from math import comb


def unequal():
    trials = fails = tight = 0
    v = [F(i, 10) for i in range(11)]
    for a, b, x, y in product(v, repeat=4):
        if x < y:
            continue
        gain = max(0, a-b, a*x-b*y)
        g = x-y
        centered = gain - (a-b)/2
        assert centered >= (a+b)*g/(2*(2-g))
        fails += centered < (a+b)*g/2
        trials += 1
    for b, y in product(v, repeat=2):
        a = b*y
        gain = max(0, a-b, a-b*y)
        assert gain - (a-b)/2 == (a+b)*(1-y)/(2*(1+y))
        tight += 1
    return trials, fails, tight


def mass(M, r, j, i):
    if i < 0 or i > r:
        return F(0)
    return F(comb(M+j, i)*comb(M-j, r-i), comb(2*M, r))


def cuts():
    adjacent = centered = even = odd = 0
    for M in (18, 27, 38, 53, 90):
        for d in range(3, 10):
            for r in range(1, 2*M//d+1):
                i = r//2
                if M-d <= i+1 or M-d <= r-i:
                    continue
                p = mass(M, r, 0, i)
                rho = F(r*d, 2*M)
                diff = F(0)
                for j in range(d):
                    for k in (i, i-1):
                        old = mass(M, r, j, k)
                        diff -= old*F(r-k, 2*(M-j))
                        if old:
                            ratio = mass(M, r, j+1, k)/old - 1
                            assert ratio == F((2*k-r)*M-(r-k)-r*j,
                                              (M-j)*(M+j-k+1))
                            adjacent += 1
                open_diff = sum(mass(M, r, 0, z)-mass(M, r, d, z)
                                for z in range(i+1, r+1))
                last = mass(M, r, d, i)
                assert diff == open_diff + (p-last)/2
                assert abs(diff/p+rho) <= rho*F(8*d*d, M)
                centered += 1
                for x, y in product((F(0), F(1, 3), F(1)), repeat=2):
                    gain = open_diff + p*x - last*y
                    error = abs(gain/p-(x-y)+rho)
                    if r % 2 == 0:
                        assert error <= rho*F(8*d, M)
                        even += 1
                    elif error >= rho/2:
                        odd += 1
    return adjacent, centered, even, odd


if __name__ == "__main__":
    print("compared imbalances, linear failures, sharp cases", unequal())
    print("adjacent ratios, centered tails, even tests, large odd errors", cuts())
