"""Count host dimensions, total rounding prices, and exact slot readout."""
from fractions import Fraction
from itertools import product
from math import isqrt
from random import Random


def schedules():
    count = fits = small = 0
    for u, d, degree, extra in product((list(range(8, 94))+[1 << i for i in (8, 16, 32, 64)]), range(4), (1, 3, 5), (2, 7)):
        m = u*(u-1)//2
        p = m+1
        t = p**degree
        a = p**d
        b = a*p**3
        exponent = 2*max(d+3, degree)+extra
        n = p**exponent
        v = isqrt(n//8)
        if 32*b > v or 4*(2*m+4*t+2) > v:
            continue
        J = (v//32)*(v//(32*b))
        H = J//a
        assert H >= 1 and J*b*4096 >= v*v
        assert H*a*b*8192 >= v*v and H*a*b <= n
        W = n//(n.bit_length()**4)
        width = min(p, isqrt(n//W))
        eta = Fraction(1, n*n)
        z = 2*Fraction(a*p, b)+4*Fraction(width*W, H*a*(b-p))+4*eta*W
        assert a*eta < Fraction(1, n)
        small += z < 1
        # Exercise the finite price at a different polynomial degree per test.
        L = s = n**degree
        cost = (L+1)**3*(W+1)*(4*s+4)
        T = 8*p*n**4
        assert T*cost+T*(T-1) <= 1088*n**(4*degree+6)
        if d == 0:
            P = 1 << ((n//n.bit_length()**2).bit_length()-1)
            G = P//H
            D = G//(p-1).bit_length()
            if G < b-p and D > 2*(2*m+1)+1:
                K = 2*P+H*(2*m+1+D+G)
                assert 3*K <= 16*P
                fits += 1
        count += 1
    assert 0 < small < count and 0 < fits < count
    return count, small, fits


def slots():
    rng = Random(1701)
    checks = layers = offsets = 0
    for N in range(1, 64):
        for width in range(1, N+2):
            K = N//width+1
            assert K == (N+width)//width
            slots = []
            for w in range(N+1):
                j = w//width
                for f in (0, 1):
                    answers = [rng.randrange(2) for _ in range(K)]
                    answers[j] = f
                    honest = 2*j+f
                    for i, ans in enumerate(answers):
                        assert (honest >= 2*i) == (j >= i)
                        assert (honest > 2*i) == (j > i or (j >= i and ans == 1))
                        checks += 1
                    slots.append((j, f))
                assert slots[-1][0] == slots[-2][0]
                layers += 1
            keys = sorted(set(slots))
            assert 1+sum(x[1] > y[1] for x, y in zip(keys, keys[1:])) == K
    for M in range(1, 120):
        R = M-1
        for left, right in product(range(M), repeat=2):
            assert left+R-R >= 0 and right-R <= 0
            offsets += 1
    return checks, layers, offsets


if __name__ == "__main__":
    print("legal scales, z below one, order fits", schedules())
    print("cut pairs, layer counts, arbitrary endpoints", slots())
