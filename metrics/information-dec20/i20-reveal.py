"""Exact finite checks of random reveal and a deliberately redundant parity gap."""
from fractions import Fraction as F
from functools import cache
from itertools import permutations, product
from math import factorial
from random import Random


def check(n, weights):
    sites = range(n)
    words = list(product((0, 1), repeat=n))
    orders = list(permutations(sites))
    full = (1 << n) - 1

    @cache
    def pred(law, i, mask, x):
        assert not mask & (1 << i)
        cells = [0, 0]
        for y in words:
            if all(x[j] == y[j] for j in sites if mask & (1 << j)):
                cells[y[i]] += weights[law][y]
        return F(cells[1], sum(cells))

    def flip(x, j):
        return x[:j] + (1-x[j],) + x[j+1:]

    def gap(i, mask, x):
        return abs(pred(0, i, mask, x) - pred(1, i, mask, x))

    influence = {}
    for i, j in permutations(sites, 2):
        m = full ^ (1 << i)
        influence[i, j] = sum(max(abs(pred(l, i, m, x) - pred(l, i, m, flip(x, j)))
                                  for x in words) for l in range(2))

    scores = []
    for x in words:
        score = 0
        for i in sites:
            m = full ^ (1 << i)
            g = gap(i, m, x)
            w = sum(influence[i, j] for j in sites if j != i)
            charge = g*g * (min(1, g/w) if w else 1) / 6
            score += charge
            mean = 0
            for order in orders:
                pos = order.index(i)
                earlier = sum(1 << j for j in order[:pos])
                d = gap(i, earlier, x)
                assert g <= d + sum(influence[i, j] for j in order[pos+1:])
                mean += d*d
            assert mean / (2*factorial(n)) >= charge
        scores.append(score)
    return scores


rng = Random(20122026)
cases = 0
for n in range(2, 6):
    words = list(product((0, 1), repeat=n))
    for _ in range(4):
        check(n, [{x: rng.randrange(1, 100) for x in words} for _ in range(2)])
        cases += 1
    p = {x: 2 + (-1)**sum(x) for x in words}
    q = dict.fromkeys(words, 2)
    scores = check(n, [p, q])
    assert set(scores) == {F(n, 192*(n-1))}
    assert sum(abs(p[x]-q[x]) for x in words) == sum(p.values()) // 2
    cases += 1
print(cases, "law pairs, every order and word, including the global parity control")
