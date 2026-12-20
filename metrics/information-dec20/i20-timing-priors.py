"""Finite checks for product versus class-dependent membership prices."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import log2, prod


def logmass(counts):
    # For masses with total N, this returns 2^(N H).
    n = sum(counts)
    return Q(n**n, prod(k**k for k in counts))


def conditional(table, label, given):
    """Exactly 2^(N H(label|given)) for integer count table."""
    counts = Counter()
    marginal = Counter()
    for row, n in table.items():
        key = tuple(row[i] for i in given)
        counts[key, row[label]] += n
        marginal[key] += n
    return logmass(counts.values()) / logmass(marginal.values())


def experiment():
    # K=1, two short and eight long payloads, denominator-five priors.
    # Two equally likely memberships and two equally likely flag coins.
    cases = 0
    for letters in combinations_with_replacement(range(10), 5):
        table = Counter()
        reports = Counter()
        for x in letters:
            short = x < 2
            for s in range(2):
                for coin in range(2):
                    flag = int((s or coin) if short else (s and coin))
                    payload = x if flag else -1
                    table[x, s, short, flag, payload] += 1
                    reports[x, s, (short, payload) if s else None] += 1
        for x, count in Counter(letters).items():
            assert reports[x, 0, None] == 2*count
            assert reports[x, 1, (x < 2, x)] == count*(1+(x < 2))
            assert reports[x, 1, (x < 2, -1)] == count*(x >= 2)
        f = conditional(table, 0, [1]) / conditional(table, 0, [1, 2, 3, 4])
        r = conditional(table, 1, [0]) / conditional(table, 1, [0, 2, 3, 4])
        assert f <= 2**35  # 20*(1+3/4)
        assert r == (Q(2**6, 3**3))**5  # 20*(3/2 - (3/4) log2 3)
        cases += 1
    return cases


def stratification():
    cases = 0
    # Among n short sites, n/3 requests and d*n active sites.
    # Check the predictor bound in exponential form at every count.
    for n in range(3, 301, 3):
        for active in range(n//3, n+1):
            exp_entropy = logmass([n//3, active-n//3])
            assert exp_entropy <= Q(3**active, 2**(n//3))
            # Weight the short class by 3/4, and enforce the reverse cap.
            # r >= 3/4*(h - log2(exp_entropy)/n), h = H(1/3).
            # With r <= 1-3h/4 this requires exp_entropy^3 >= 3^(6n)/2^(8n).
            if exp_entropy**3 * 2**(8*n) >= 3**(6*n):
                assert 36*active > 19*n
                assert Q(3, 8) + Q(3*active, 4*n) > Q(37, 48)
            cases += 1
    return cases


if __name__ == "__main__":
    assert 3**53 > 2**84
    print("Product laws and active counts:", experiment(), stratification())
    print("K=64, reverse cap, product forward and strict universal bound:",
          1.5 - .75*log2(3), 49, 37*64/48)
