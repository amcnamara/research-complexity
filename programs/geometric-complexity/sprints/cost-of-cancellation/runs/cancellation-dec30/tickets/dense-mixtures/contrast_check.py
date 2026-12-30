"""Exact small checks for the sign-cell and adaptive-threshold argument."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import exp, log, sqrt
from random import Random


def innovation():
    # At least half of the first 8 sign strings survive conditioning
    # on an inequality between two adjacent bits. Adjoin 92 independent
    # signs to put the probability above the 2^(-.01*p*q) threshold.
    n = 8
    cube = list(product((-1, 1), repeat=n))
    cell = [s for s in cube if s[0] <= s[1] and s[4] <= s[5]]
    assert len(cell)*2 >= len(cube)
    counts = [Counter(s[:i] for s in cell) for i in range(n+1)]

    def xi(s, i):
        return s[i]-F(counts[i+1][s[:i]+(1,)]-counts[i+1][s[:i]+(-1,)], counts[i][s[:i]])

    c = [[sum(xi(s, i)*s[j] for s in cell)/len(cell) for j in range(n)] for i in range(n)]
    assert all(not c[i][j] for i in range(n) for j in range(i))
    assert c[0][1] and c[4][5]
    assert min(c[i][i] for i in range(n)) >= F(1, 2)
    for bits in product((0, 1), repeat=n):
        y = [sum(a*b for a, b in zip(row, bits)) for row in c]
        for exception in range(n):
            known = {exception: bits[exception]}
            for i in reversed(range(n)):
                if i not in known:
                    v = y[i]+F((-1)**i, 5)-sum(c[i][j]*b for j, b in known.items())
                    known[i] = int(v > c[i][i]/2)
            assert tuple(known[i] for i in range(n)) == bits
    print("correlated prefixes in sign cell, reverse decodings", len(cell), n*2**n)


def thresholds():
    # Optimize the level and order *after* seeing the tuple, including ties
    # in the ordering. Verify the integrated upper bound on this finite law.
    rng = Random(19)
    t, m = 5, 4
    states = list(product(range(m), repeat=t))
    counts = [((m+1)**a.count(0)) for a in states]
    assert sum(counts) == (2*m)**t
    for num in (1, 2, 5):
        levels = []
        for _ in range(num):
            order = [[rng.randrange(7) for _ in range(m)] for __ in range(t)]
            for cutoff in range(8):
                mask = [[int(x >= cutoff) for x in row] for row in order]
                levels.append((mask, sum(map(sum, mask))))
        total = sum(weight*max(u-4*m*sum(row[a] for row, a in zip(mask, state))
                               for mask, u in levels)
                    for weight, state in zip(counts, states))
        assert total <= 16*(1+log(num))*m*sum(counts)
    print("adaptive thresholds, tuples per order family", len(states))


def clip():
    # A surplus common to all subsets can be factored either through
    # a constant column or two complementary columns.
    subsets = list(product((0, 1), repeat=4))
    extra = 37
    n = 0
    for bits in subsets:
        for s in subsets:
            for sig in product((-1, 1), repeat=4):
                weight = [2+x for x in sig]
                loss = sum(v for a, b, v in zip(bits, s, weight) if a != b)
                raw = [loss, extra*s[0], extra*(1-s[0])]
                assert sum(raw) == loss+extra
                assert sum(raw[:1]) == loss
                for kept in (0, 1):
                    assert sum(raw[1:]) == extra
                    if bits == s:
                        assert sum(raw) == extra
                    assert max(0, sum(raw[1:])-extra) == 0
                    assert sum(1 for t in subsets if t[0] == kept)*4 < 3*len(subsets)
                n += 1
    print("complementary-column examples", n)


def constants():
    for p in (4, 11, 100, 10**4, 10**9, 10**50):
        for r in (1, p*p, p**4):
            for delta in (.5, .001, 1/(16*p)):
                K = log(4096*r*p/delta)
                k = int(p/(256*K))
                assert log(r)+log(2+12288*p*p*sqrt(2*K)/delta) <= 5*K
                assert 7*K*k+p*log(2)/4 < p*log(2)/2
                assert 3*delta/(65536*sqrt(K*max(1, k))) <= delta/(512*sqrt(p))
                assert delta*sqrt(2*K/max(1, k))/(2**18*K) <= delta/(8192*sqrt(p))
    assert 1/4-(1-exp(-1))/2 < -1/16
    print("parameter combinations", 54)


if __name__ == "__main__":
    innovation()
    thresholds()
    clip()
    constants()
