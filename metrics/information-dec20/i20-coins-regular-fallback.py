"""Two exact controls for a common-atom observation channel."""
from fractions import Fraction as F
from itertools import product
from math import prod

rows = ((5, 4, 3, 0), (4, 0, 3, 5), (6, 6, 0, 0))
states = range(3)
obs = range(4)


def kernel(x, t, y):
    return (F(rows[x][y], 12)-t*(not y))/(1-t)


def lower(t, u, a, b):
    assert 0 <= t < u < F(1, 3)
    keep = (1-u)/(1-t)
    return keep*(a == b)+(1-keep)*(b == 0)


def fibers():
    tests = 0
    for x in states:
        for t, u, v in ((F(0), F(1, 8), F(1, 4)), (F(1, 16), F(1, 4), F(1, 4))):
            for b in obs:
                assert kernel(x, t, b) == sum(kernel(x, u, a)*lower(t, u, a, b) for a in obs)
            for levels in ((u, v), (u, u, u)):
                for letters in product(obs, repeat=len(levels)):
                    weight = sum(prod(kernel(x, s, a)*lower(t, s, a, b)
                                      for s, a in zip(levels, letters))
                                 /kernel(x, t, b)**(len(levels)-1)
                                 for b in obs if kernel(x, t, b))
                    assert (weight > 0) == all(rows[x][a] for a in letters)
                    tests += 1
    return tests


def split():
    # Condition on one fixed message. The forbidden event is X[0]=1.
    xwords = list(product(states, repeat=2))
    ywords = list(product(obs, repeat=2))
    prior = {x: F(1+2*(x[0] == x[1]), 15) for x in xwords}
    assert sum(prior.values()) == 1
    t, u, v = F(1, 16), F(1, 8), F(1, 4)

    def law(x, s, y):
        return prod(kernel(a, s, b) for a, b in zip(x, y))

    def post(s, y):
        if not (m := sum(prior[x]*law(x, s, y) for x in xwords)):
            return F(0)
        return sum(prior[x]*law(x, s, y) for x in xwords if x[0] == 1)/m

    def lift(x, b, s, a):
        return law(x, s, a)*prod(lower(t, s, i, j) for i, j in zip(a, b))

    g = {b: post(t, b) for b in ywords}
    h = {c: sum(prod(lower(t, v, i, j) for i, j in zip(c, b))*g[b]
                for b in ywords) for c in ywords}
    gn = {a: post(u, a) for a in ywords}
    weights = {}
    for x, b in product(xwords, ywords):
        if not (m := law(x, t, b)):
            continue
        for a, c in product(ywords, repeat=2):
            if (w := prior[x]*lift(x, b, u, a)*lift(x, b, v, c)/m):
                key = b, a, c
                weights[key] = weights.get(key, 0)+w
    assert sum(weights.values()) == 1
    for b in ywords:
        assert not sum(w*(gn[a]-g[b]) for (d, a, c), w in weights.items() if b == d)
    for c in ywords:
        assert not sum(w*(g[b]-h[c]) for (b, a, d), w in weights.items() if c == d)
    for s in sorted(set(h.values())):
        lhs = sum(w*gn[a] for (b, a, c), w in weights.items() if h[c] <= s)
        assert lhs**2 <= 4*s
    return len(weights), len(set(h.values()))


if __name__ == "__main__":
    print("Support tests:", fibers())
    print("Coupled records and thresholds:", split())
