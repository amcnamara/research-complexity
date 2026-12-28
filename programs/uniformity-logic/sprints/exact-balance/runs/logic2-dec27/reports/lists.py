"""Rational and finite checks for the simultaneous-output argument."""
from fractions import Fraction as F
from math import comb
from itertools import product


def cheb_num(n, x, deg):
    # n^deg times T_deg((n+1-2x)/n).
    a, b = 1, n + 1 - 2*x
    for _ in range(deg):
        a, b = b, 2*(n+1-2*x)*b - n*n*a
    return a


def peaks():
    count = 0
    for n in range(1, 65):
        for degree in range(1, 25):
            peak = cheb_num(n, 0, degree)
            assert peak*n >= (n + degree*degree)*n**degree
            for x in range(1, n+1):
                assert abs(cheb_num(n, x, degree)) <= n**degree
                count += 1
    return count


def censored():
    # Uniform masks versus the even-parity population. Atom error 2^-n.
    # Full total variation is 1/2 despite vanishing atom error.
    checks = 0
    for n in range(2, 14):
        masks = list(product(range(2), repeat=n))
        tilt = [1 if sum(u) % 2 == 0 else -1 for u in masks]
        for cap in range(n+1):
            keep = [d for u,d in zip(masks, tilt) if sum(u) <= cap]
            assert len(keep) == sum(comb(n,i) for i in range(cap+1))
            tv = F(len(keep) + abs(sum(keep)), 2*(1 << n))
            assert tv <= F((n+1)**cap, 1 << n)
            if cap == n:
                assert tv == F(1,2)
            checks += 1
    return checks


def flags():
    # m independent full prefixes of length 2^j, tested on m distinct bits.
    # Count all masks on the gate-open subsequence in the block limit.
    cases = 0
    for m in range(1, 25):
        avg = sum(i*comb(m,i)*3**(m-i) for i in range(m+1))
        assert F(avg,4**m) == F(m,4)
        for j in range(m//2+1, m+1):
            tail = sum(comb(m,i)*3**(m-i) for i in range(j,m+1))
            assert F(tail,4**m) * (F(j,m)-F(1,4))**2 <= F(3,16*m)
            cases += 1
    return cases


if __name__ == "__main__":
    print("polynomial values, list comparisons, gate tails", peaks(), censored(), flags())
