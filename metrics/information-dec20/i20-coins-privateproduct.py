"""Exact entropy accounting for two hidden observation coordinates."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod


def law(rule, p, q):
    # Columns: inputs 0,1, observations 2,3, auxiliary 4, reports 5,6.
    # Binary equal input priors. Each observation is blank with chance 1/2.
    data = Counter()
    for x, y, b, d, e, f, r in product(range(2), repeat=7):
        obs = x if not b else 2
        oth = y if not d else 2
        if rule % 2:
            u = (x ^ y ^ e, f)  # Noise on the sign product.
        else:
            u = (x ^ e, y ^ f)
        u += (r,)
        # Each output is fair at fixed inputs after averaging the two
        # blank indicators, the auxiliary, and the fair independent bit r.
        if rule < 2:
            z, w = d ^ u[0], b ^ u[1]
        elif rule < 4:
            z, w = d, d ^ r
        elif rule < 6:
            z, w = b ^ d, d ^ u[1]
        else:
            z, w = r, r ^ b ^ d
        prob = F(1, 32)*(p if e else 1-p)*(q if f else 1-q)
        if prob:
            data[x, y, obs, oth, u, z, w] += prob
    return data


def verify(data):
    assert sum(data.values()) == 1
    pair = Counter()
    for row, prob in data.items():
        pair[row[:2]+row[-2:]] += prob
    assert len(pair) == 16 and set(pair.values()) == {F(1, 16)}
    scale = 1280

    @cache
    def h(fields):
        # Represents entropy H by 2^(scale*H). Condition by division.
        mass = Counter()
        for row, prob in data.items():
            mass[tuple(row[int(i)] for i in fields)] += prob
        assert all((scale*p).denominator == 1 for p in mass.values())
        return prod((1/p)**int(scale*p) for p in mass.values())

    def cond(a, b):
        return h(a+b)/h(b)

    def info(a, b, c):
        return cond(a, c)/cond(a, b+c)

    d = info("0", "1", "234")
    wire = info("01", "4", "23")
    v1, v2 = info("0", "43", "2"), info("1", "42", "3")
    w1, w2 = info("0", "41", "2"), info("1", "40", "3")
    assert wire == v1*v2*d and w1 == v1*d and w2 == v2*d
    assert d >= 1
    c = info("56", "4", "01")
    c1, c2 = info("5", "41", "0"), info("6", "40", "1")
    residual = info("5", "6", "401")
    assert c == c1*c2*residual and residual >= 1
    alt = info("5", "43", "0")*info("6", "42", "1")
    return d, residual, alt > c, wire, v1, w1


def controls():
    cases = cross = extra = positive = 0
    for rule, p, q in product(range(8), (F(0), F(2, 5), F(1, 2)),
                               (F(0), F(1, 2), F(3, 4))):
        d, res, over, wire, v1, w1 = verify(law(rule, p, q))
        if rule % 2 and p == F(2, 5):
            # Exponentiated l = 1-h(2/5) with scale 1280.
            ell = 2**1280 * F(2, 5)**512 * F(3, 5)**768
            assert d**4 == v1**4 == w1**2 == ell and wire == d**3
        cases += 1
        cross += d > 1
        extra += res > 1
        positive += over
    assert min(cross, extra, positive) > 0
    return cases, cross, extra, positive


def erasure(d, q):
    cases = 0
    for x in range(d):
        margin = Counter()
        for label in range(d):
            if x == label:
                continue
            for z in range(d):
                p = 0 if z == x else q if z == label else (1-q)/(d-2)
                margin[z] += p/(d-1)
                cases += 1
        assert all(margin[z] == F(x != z, d-1) for z in range(d))
    # 2^(denominator * seed threshold)
    k, n = q.numerator, q.denominator
    exp = (d-1)**n * q**k * ((1-q)/(d-2))**(n-k)
    return cases, exp


if __name__ == "__main__":
    print("Laws, positive D, positive report residual, V overcharge:", controls())
    a, x = erasure(4, F(2, 3))
    b, y = erasure(5, F(3, 4))
    assert (x, y) == (2, 9)
    print("Erasure kernel cells and seed powers:", a+b, x, y)
