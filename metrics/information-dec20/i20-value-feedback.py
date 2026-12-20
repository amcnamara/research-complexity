"""Exact checks for the one-feedback comparison, including both chain rules."""
from fractions import Fraction as F
from itertools import product
from math import prod
from functools import lru_cache
from collections import defaultdict


@lru_cache(None)
def factors(n):
    assert n > 0
    d, result = 2, []
    while d*d <= n:
        while n % d == 0:
            result.append(d)
            n //= d
        d += 1
    if n != 1:
        result.append(n)
    return result


def combine(*terms):
    # Coefficients of log2(prime), kept as exact rational numbers.
    acc = defaultdict(F)
    for weight, vector in terms:
        for prime, value in vector.items():
            acc[prime] += weight * value
    return {k: v for k, v in acc.items() if v}


def entropy(weights):
    acc = defaultdict(F)
    for w in weights:
        if w:
            for p in factors(w.denominator):
                acc[p] += w
            for p in factors(w.numerator):
                acc[p] -= w
    return combine((1, acc))


def cmi(law, a, b, c):
    def H(columns):
        p = defaultdict(F)
        for row, weight in law:
            p[tuple(row[j] for j in columns)] += weight
        return entropy(p.values())
    return combine((1, H(a+c)), (1, H(b+c)), (-1, H(c)), (-1, H(a+b+c)))


def bern(bit, p):
    return p if bit else 1-p


def split():
    words = list(product(range(2), repeat=3))
    law = []
    for x, y, seed, t, m in product(words, words, range(2), range(2), range(2)):
        w = F(1, 2) * prod(bern(i, F(2, 5)) for i in x)
        w *= prod(bern(i == j, F(3, 4)) for i, j in zip(x, y))
        w *= bern(t, F(1 + (seed + y[0] + 2*y[1] + 3*y[2]) % 5, 6))
        w *= bern(m, F(1 + (seed + 2*t + 3*x[0] + 2*x[1] + x[2]) % 6, 7))
        law.append((x + y + (seed, t, m), w))
    assert sum(w for _, w in law) == 1
    X, Y, J, M = [0, 1, 2], [3, 4, 5], [6, 7], [8]
    rev, fwd = [], []
    for i in range(3):
        u, x, y = J + X[:i] + Y[i+1:], [i], [i+3]
        assert not cmi(law, x, u, y)
        assert not cmi(law, M, y, u+x)
        assert not cmi(law, Y[:i], x+M, u+y)
        rev.append((1, cmi(law, y, u, x)))
        fwd.append((1, cmi(law, x, M, y+u)))
    assert combine(*rev) == cmi(law, Y, J, X) != {}
    assert combine(*fwd) == cmi(law, X, M, Y+J) != {}
    return len(law)


def tagged(p):
    # The blank entry V is the only state-dependent part of the response map.
    law = []
    joint = defaultdict(F)
    for x in range(3):
        branches = [(x, F(1, 2)), (6, p)]
        branches += [(w+3, (F(1, 2)-p)/2) for w in range(3) if w != x]
        for y, mass in branches:
            for u, v in product(range(2), range(3)):
                prob = 2*p if y < 3 else F(y == 6)
                w = mass * bern(u, prob) * (F(v != x, 2) if u else F(v == 0))
                law.append(((x, y, u, v), w/3))
                for z in range(3):
                    out = F(z != y, 2) if y < 3 else F(z == (v if y == 6 else y-3))
                    joint[x, z] += w*out
    assert all(joint[x, z] == F(x != z, 2) for x, z in product(range(3), repeat=2))
    assert cmi(law, [1], [2], [0]) == combine((F(1, 2), entropy([2*p, 1-2*p])))
    assert cmi(law, [0], [3], [1, 2]) == combine((p, {3: 1, 2: -1}))


def diagnostic(theta):
    law = []
    for group, x, i, j in product(range(2), range(3), range(3), range(3)):
        if (i, j)[group] != x:
            continue
        weight = bern(group, theta)/9
        for y in (i, 3):
            for v in range(3):
                q = F(v != i, 2) if y != 3 or not group else F(1, 3)
                law.append((((group, x), (y, j), y, v), weight*q/2))
    assert cmi(law, [1], [2], [0]) == {2: 1, **({3: theta/2} if theta else {})}
    assert cmi(law, [0], [3], [1, 2]) == combine(((1-theta)/2, {3: 1, 2: -1}))


if __name__ == "__main__":
    print("three-site transcript atoms", split())
    for i in range(21):
        tagged(F(i, 40))
        diagnostic(F(i, 20))
    print("tagged thresholds and diagnostic priors", 21, 21)
