"""Finite checks for the new moment bound. Uses only integer/rational arithmetic."""

from fractions import Fraction as F
from itertools import combinations
from math import comb


def all_markings():
    # The mark event may depend arbitrarily on which positions are selected.
    # Bound its probability conditional on each included witness by the
    # largest actual conditional probability (rho), even when it is large.
    checked = 0
    for d in range(2, 6):
        for ell in range(1, d + 1):
            labels = list(map(set, combinations(range(d), ell)))
            den = len(labels)
            for r in range(1, d + 1):
                inc = [sum(1 << t for t, x in enumerate(labels) if i in x)
                       for i in range(r)]
                z = [len(x.intersection(range(r))) for x in labels]
                u = F(ell*r, d)
                assert F(sum(z), den) == u
                assert F(sum(v*v for v in z), den) <= u*(1+u)
                for marking in range(1 << den):
                    rho = max(F((mask & marking).bit_count(), mask.bit_count())
                              for mask in inc)
                    miss = 1 - F(marking.bit_count(), den)
                    assert (1 - 2*rho)*u <= (1+u)*miss
                    checked += 1
    return checked


def endpoints():
    # At the smallest permitted label size, try all counts of heavy
    # partners. Use a tail and an incidence loss larger than needed.
    checked = 0
    for n in (1282, 1283, 1493, 4096, 8191):
        for s in range(n):
            u = F(1280*s, n-2)
            factor = F(255, 256) * u / (1+u)
            miss = factor * (n - 1 - F(n, 128))
            b = s + F(n, 64)
            a = n - 1 - miss
            assert min(a, b) <= F(n, 20)
            cross = factor * (F(n, 4) - F(n, 128))
            assert cross >= min(s, F(n, 20))
            if min(s, n-s) < F(n, 4):
                assert s*(n-s) + F(n*n, 20) <= n*n//4
            checked += 1
    return checked


def weak_order():
    # Fixed-side order is essential. In this abstract mark model, labels
    # remain uniform but are ignored. Low observations use raw bit one.
    # High observations use one except for a common rare zero. The first
    # half of endpoints read that bit. All other outputs are constant zero.
    n, ell = 16384, 4096
    rho = F(1, 2048)
    pairs = comb(n, 2)
    same = comb(n//2, 2)
    b = F(1, 2) + F(n*n//4, n*(n-1))
    plus = 1 - F(same, pairs)
    minus = 1 - (1-rho)*F(same, pairs)
    assert plus == b
    # exp(-16) < 2^(-16). Even this loose allowance is violated.
    assert ell == 16*256
    slack = F(n, n-1) * F(1, 2**16)
    assert (plus+minus)/2 > b + slack
    return (plus+minus)/2 - b, slack


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    print("label marking cases", all_markings())
    print("heavy partner counts", endpoints())
    print("weak-order excess and upper allowance", *weak_order())
