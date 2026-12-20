"""Exact one-site flag correction after arbitrary posterior restrictions."""
from fractions import Fraction as F
from itertools import product


def mean(p, x):
    return sum(a*b for a, b in zip(p, x))


def cov(p, x, y):
    return mean(p, [a*b for a, b in zip(x, y)]) - mean(p, x)*mean(p, y)


def tilt(p, weights):
    total = mean(p, weights)
    return [a*b/total for a, b in zip(p, weights)]


def correction():
    cases = nonzero = zeros = 0
    for row in ((F(1, 10), F(1, 2), F(2, 5)), (F(1, 3),)*3):
        l = [F(1, 3)/x for x in row]
        for delta in (F(1, 12), F(1, 1000)):
            odds = [a/(1-delta*a) for a in l]
            for counts in product(range(5), repeat=3):
                if not sum(counts):
                    continue
                p = [F(a, sum(counts)) for a in counts]
                p0 = tilt(p, [1-delta*a for a in l])
                p1 = tilt(p, l)
                prob = delta*mean(p, l)
                for w in product((-2, 0, 1), repeat=3):
                    v = [F(-3), F(1), F(2)]
                    v = [a-mean(row, v) for a in v]
                    lifted = [a/b for a, b in zip(v, l)]
                    a = prob/delta*cov(p1, lifted, w)
                    b = (1-prob)*cov(p0, v, w) + prob*cov(p1, v, w)
                    residual = -(1-prob)*mean(p0, v)*cov(p0, odds, w)/mean(p0, odds)
                    assert a-b == residual
                    nonzero += bool(residual)
                    zeros += bool(0 in counts)
                    cases += 1
    return cases, nonzero, zeros


def spike(k):
    # Standardized sum of k fair ternary letters. Replace the law by
    # the all-positive point with probability 1/k, then prune that excess.
    e = F(1, k)
    event = F(1, 3**k)
    keep_at_spike = (1-e)*event/((1-e)*event+e)
    retained = (1-event)*(1-e) + ((1-e)*event+e)*keep_at_spike
    second = 1-e + e*F(3*k, 2)
    var = second - e**2*F(3*k, 2)
    assert retained == 1-e and var == F(5, 2)*(1-e)
    return var


if __name__ == "__main__":
    print("cells, corrections, posterior zeros", correction())
    print("pre-prune variance", [spike(k) for k in (2, 16, 256, 4096)])
