"""Compare the sampling probabilities and pair moments by exact enumeration."""
from fractions import Fraction as F
from itertools import product
from math import comb


def verify(d, n):
    b, c = 2**d, n//(2**d)
    q, s = F(1, b), F(b, 2*(b-1))
    weights = [comb(n, k)*(b-1)**(n-k) << (n*n-(k-c)**2) for k in range(n+1)]
    mass = sum(weights)
    shift = F(sum((k-c)*w for k, w in enumerate(weights)), mass)
    second = F(sum((k-c)**2*w for k, w in enumerate(weights)), mass)
    same = F(1, 4) + 3*s*shift/(2*n)
    diff = (F(1, 4) + s*shift/n
            + s*s*(second-n*q*(1-q)-(1-2*q)*shift)/(n*(n-1)))
    if d*n <= 16:
        den = a = z = 0
        for blocks in product(range(b), repeat=n):
            k = blocks.count(b-1)
            w = 1 << (n*n-(k-c)**2)
            den += w
            assert weights[k] == w*comb(n, k)*(b-1)**(n-k)
            if blocks[0] & 1:
                a += w * ((blocks[0] >> 1) & 1)
                z += w * (blocks[1] & 1)
        assert den == mass and F(a, den) == same and F(z, den) == diff
    return same, diff, q*s*s*(1-q)


if __name__ == "__main__":
    for d in (2, 3, 4, 5):
        for scale in (1, 2, 4, 8, 16):
            n = (2**d)*scale
            same, diff, gap = verify(d, n)
            if d == 2 and scale >= 4:
                assert n*(F(1,4)-diff) > gap/2 > n*(F(1,4)-same)
            assert same != diff
            print(d, n, float(n*(same-diff)), float(gap))
