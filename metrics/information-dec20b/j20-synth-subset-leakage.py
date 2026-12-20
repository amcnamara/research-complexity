"""Exact energy checks and floating relative-entropy controls."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, log, prod


def check(s, t):
    # Channels depend differently on the first three letters.
    probs = [[F(3, 5) if x <= i else F(2, 5) for x in range(s)]
             for i in range(3)]

    def means(subset):
        return tuple(sum(row[j] for j in subset)/len(subset) for row in probs)

    ref = means(range(s))

    def energy(subset):
        return sum((a-b)**2/(b*(1-b)) for a, b in zip(means(subset), ref))

    sets = list(combinations(range(s), t))
    costs = {x: energy(x) for x in sets}
    average = sum(costs.values()) / len(sets)
    assert average == F(s-t, t*(s-1)) * sum(energy([x]) for x in range(s))/s
    good = [x for x in sets if costs[x] <= 2*average]
    assert 2*len(good) >= len(sets)
    picked = []
    for x in good:
        if all(2*len(set(x).intersection(y)) <= t for y in picked):
            picked.append(x)
    ball = sum(comb(t, j)*comb(s-t, t-j) for j in range(t//2+1, t+1))
    assert len(picked)*ball >= len(good)
    assert F(ball, len(sets))**2 <= F(4*t, s)**t

    def transcript(p):
        return [prod(float(a if y else 1-a) for a, y in zip(p, w))
                for w in product(range(2), repeat=len(p))]

    def kl(p, q):
        return sum(x*log(x/y) for x, y in zip(p, q))

    assert len(picked) >= 3
    pair_ref = transcript(ref + ref)
    for correlated in (False, True):
        pairs = [(i, j) for i, j in product(range(3), repeat=2)
                 if not correlated or i == j or (i, j) == (0, 2)]
        weights = [float(F(i+1, len(pairs)*(len(pairs)+1)//2))
                   for i in range(len(pairs))]
        laws = [transcript(means(picked[i]) + means(picked[j])) for i, j in pairs]
        mix = [sum(w*x for w, x in zip(weights, col)) for col in zip(*laws)]
        info = sum(w*kl(p, mix) for w, p in zip(weights, laws))
        radius = sum(w*kl(p, pair_ref) for w, p in zip(weights, laws))
        assert abs(radius - info - kl(mix, pair_ref)) < 1e-12
        assert info <= radius + 1e-12 <= 4*float(average) + 2e-12
    print("S, t, all, retained, packed", s, t, len(sets), len(good), len(picked))


if __name__ == "__main__":
    for st in [(16, 1), (16, 2), (16, 3), (18, 4), (256, 1)]:
        check(*st)
