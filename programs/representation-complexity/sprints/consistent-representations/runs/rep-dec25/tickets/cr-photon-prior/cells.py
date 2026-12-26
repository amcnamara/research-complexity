"""Deterministic controls for feedback.md and equal.md. No input files."""
from fractions import Fraction as Q
from itertools import product
from math import exp, expm1, fsum, log1p


def fair_reference():
    seen = 0
    for length in range(6):
        for weights in product([Q(0), Q(1, 7), Q(2, 3), Q(1)], repeat=length):
            s = sum(weights, Q(0))
            total = Q(0)
            for bits in product([0, 1], repeat=length):
                r = sum((w*b for w, b in zip(weights, bits)), Q(0))
                total += (s-2*(r+1))**2/(2*(r+1))
            assert total <= 2 * 2**length
            seen += 1
    print(seen, "weighted reference tests over every fair reveal passed.")


def addresses():
    # One padding label per half in each block has no mass.
    # Every word on four addresses x three blocks, both address columns.
    trials = 0
    for truth, guess in product(product(range(4), repeat=3), repeat=2):
        for j in range(2):
            lhs = [(x >> j) & 1 for x in truth]
            rhs = [(x >> j) & 1 for x in guess]
            hamming = sum(a != b for a, b in zip(lhs, rhs))
            worst = max(abs(sum(((collection >> (2*i+a)) & 1) -
                                ((collection >> (2*i+b)) & 1)
                                for i, (a, b) in enumerate(zip(lhs, rhs))))
                        for collection in range(1 << 6))
            assert worst == hamming
            trials += 1
    print(trials, "small address comparisons passed over all unions.")


def silence(m, groups):
    # A group is a multiplicity and the miss probability of one site in an
    # amplified test. Inclusion probability is 1/m for each site.
    return fsum(s*log1p(-(1-rho)/m) for s, rho in groups)


def cell(s, groups, bins, tol):
    assert sum(c for c, _ in groups) == s
    m = 1
    prob = 1.0
    mean = reciprocal = loss = 0.0
    while True:
        quiet = silence(m, groups)
        stop = prob * exp(quiet)
        mean += m*stop
        reciprocal += stop/m
        # A specific bin is silent if every positive either missed it or
        # contributed no click. Linearity, no independence between bins.
        b = bins*m
        hits = -b * expm1(silence(b, groups))
        loss += stop*(s-hits)
        prob *= -expm1(quiet)
        m *= 2
        if m >= 4*(1+s) and prob < 1e-18:
            break
    # Beyond m the chance of reaching the following scale is at most 1/4.
    # These bounds cover the unsummed tail, not floating-point roundoff.
    mean += 2*m*prob
    reciprocal += prob/m
    loss += prob*s
    assert mean <= 24*(1+s)
    assert reciprocal*(1+s) <= 16
    assert -1e-10 <= loss <= tol*s/3
    return mean/(s+1), reciprocal*(s+1), loss/max(1, s)


def bins_control():
    tol = 1/4096
    bins = int(64/tol)
    rho = tol/6
    rows = []
    for s in [0, 1, 2, 3, 6, 15, 63, 200, 1001, 40960, 10**6, 10**10]:
        for groups in [[(s, rho)], [(s, rho/16)], [(s//2, rho), (s-s//2, rho/16)]]:
            rows.append(cell(s, groups, bins, tol))
    print(len(rows), "cell tests, normalized expected scale, reciprocal and loss maxima",
          *(f"{max(values):.8f}" for values in zip(*rows)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    fair_reference()
    addresses()
    bins_control()
