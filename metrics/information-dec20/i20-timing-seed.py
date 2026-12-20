"""Checks for the shared seed at minimum erasure traffic."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb, log2, sqrt


def masks():
    checks = 0
    for n in range(2, 10):
        for l in range(1, n):
            for subset in combinations(range(n), l):
                S = sum(1 << i for i in subset)
                freq = Counter((z.bit_count(), z & S) for z in range(1 << n))
                for k in range(l+1):
                    marks = [sum(1 << i for i in c) for c in combinations(subset, k)]
                    for j in range(n-l+1):
                        patterns = comb(l, k)
                        counts = [freq[k+j, m] for m in marks]
                        assert counts == [comb(n-l, j)]*patterns
                        # Distribution of a first hit in three independent attempts.
                        p = Q(sum(counts), comb(n, k+j))
                        one = Q(counts[0], comb(n, k+j))
                        assert patterns*one*(1+(1-p)+(1-p)**2) == 1-(1-p)**3
                        checks += 1
    return checks


def h(x):
    return -x*log2(x)-(1-x)*log2(1-x) if 0 < x < 1 else 0.


def price(p, z, rho):
    return h(rho*p+(1-rho)*z)-rho*h(p)-(1-rho)*h(z)


def flags():
    checks = 0
    for z in range(12):
        for d in range(z, 12):
            for t in range(d+1, 13):
                for p in range(t, 13):
                    l = Q(t-d, p-z)
                    b = Q(d, 12)-l*Q(z, 12)
                    assert 0 < l <= 1 and 0 <= b <= 1-l
                    assert Q(t, 12) == b+l*Q(p, 12)
                    assert (l == 1) == (t == p and d == z)
                    for rho in (1/16, .25, .5, .8, .995):
                        assert price(t/12, d/12, rho) <= l*price(p/12, z/12, rho)+1e-12
                        checks += 1
    return checks


def optimum():
    v = (7-sqrt(17))/8
    d = v/(2-v)
    assert abs(v-(.25+.5*d)) < 1e-14
    r = price(.5, d, .5)
    print("Fair forward, reverse, shared seed, sum:", v, r, .5, v+r+.5)


if __name__ == '__main__':
    print("Lists and flag prices:", masks(), flags())
    optimum()
