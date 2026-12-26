"""Audit the sign-layer calculation by enumerating counts of pairings.
All comparisons are on integers or fractions, including the log threshold.
"""

from fractions import Fraction as F
from math import comb, factorial

R = 4*(2 + 21*16*5)
K = 13312*R
STEP = 32*K
PREF = 432*64*R


def matchings(t):
    return 0 if t % 2 else factorial(t)//(2**(t//2)*factorial(t//2))


def pairs(limit):
    # Number of equal-sign pairings for a plus and d minus signs.
    ways = [matchings(i) for i in range(limit+1)]
    for s in range(0, limit+1, 2):
        for a in range(s+1):
            d = s-a
            mono = ways[a]*ways[d]
            k = min(a, d)
            assert mono*4**k <= ways[s]*3**k
            if k and k % 2 == 0:
                assert mono*2**(k//2) <= ways[s]
            if a and d:
                x, y = sorted((a, d))
                assert (x-1)*16 <= (s-1)*9
                if x >= 2:
                    assert mono == (x-1)*ways[x-2]*ways[y]
    # Signed expectation via one pick per pair and all compulsory signs.
    layers = 0
    for t in range(limit+1):
        for d in range(t+1):
            a = t-d
            for j in range(t+1):
                r = min(j, t-j)
                s = 2*r
                assert j+r <= min(t, 2*j)
                direct = sum((-1)**k * comb(d, k) * comb(a, j-k)
                             for k in range(j+1))
                via_pairs = 0
                for u in range(0, s+1, 2):
                    if u > d or s-u > a:
                        continue
                    forced_minus = d-u if j > r else 0
                    via_pairs += (comb(d, u)*comb(a, s-u)*ways[u]*ways[s-u]
                                  * (-1)**(u//2+forced_minus))
                assert direct*comb(t, s)*ways[s] == via_pairs*comb(t, j)
                layers += 1
    print("width through", limit, "sign count and layer triples", layers)


def log_interval(x):
    # log x = 2 atanh((x-1)/(x+1)), 1 <= x <= 2.
    assert 1 <= x <= 2
    y = F(x-1, x+1)
    m = 18
    small = 2*sum(y**(2*j+1)/(2*j+1) for j in range(m))
    return small, small+2*y**(2*m+1)/((2*m+1)*(1-y*y))


def constants():
    assert R == 6728
    assert F(416, K) == F(1, 32*R)
    b = 1-F(1, 16*R)
    assert (1+b*b)/2 <= 1-F(3, 64*R)
    assert F(3, 64*R)-F(416, K) == F(1, 64*R)
    assert 1-R*(1-b) == F(15, 16)
    power = PREF.bit_length()-1
    bounds = [64*R*(power*x+y) for x, y in zip(log_interval(2),
                                               log_interval(F(PREF, 2**power)))]
    threshold = int(bounds[0])+1
    assert threshold-1 < bounds[0] < bounds[1] < threshold
    print("R", R, "K", K, "first positive q at", STEP, "prefactor", PREF)
    print("first improvement over 1 at q", threshold, "n", threshold*STEP)
    for n in [512, STEP-1, STEP, STEP+1, threshold*STEP-1, threshold*STEP]:
        q = n//STEP
        m = (n+4*K-1)//(4*K)
        assert 8*q <= m and 4*q < m
        assert 32*q <= n and 10*q <= n
        assert (q == 0) == (n < STEP)
        assert (q > bounds[1]) == (n >= threshold*STEP)
        print("n", n, "q", q, "smaller pyramid side", m)


if __name__ == "__main__":
    pairs(72)
    constants()
