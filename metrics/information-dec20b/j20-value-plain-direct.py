"""Check posterior normalization and regrouping in the no-observation lemma."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

rng = Random(2701)
states, letters, modes = range(5), range(6), range(3)
slots = range(3)  # 0 fallback, 1 ratio <= 1, 2 ratio in (1,2]


def law(space, low=0):
    a = [rng.randint(low, 4) for _ in space]
    if not sum(a):
        a[0] = 1
    return [F(x, sum(a)) for x in a]


def tv(p, q):
    return sum(abs(x-y) for x, y in zip(p, q, strict=True))/2


def lifted(arrays, word, w, space):
    return [sum(w[b]*prod(arrays[b][x][z] for x, z in zip(word, out))
                for b in modes) for out in product(space, repeat=len(word))]


def ideal(c, word, space):
    return [prod(c[x][z] for x, z in zip(word, out))
            for out in product(space, repeat=len(word))]


def test():
    p, w = law(states, 1), law(modes, 1)
    c = [law(letters) for x in states]
    a = [[law(letters) for x in states] for b in modes]
    q = [(sum(p[x]*c[x][z] for x in states) + F(1, len(letters)))/2
         for z in letters]
    assert all(sum(p[x]*max(1, c[x][z]/q[z]) for x in states) <= 3 for z in letters)

    def slot(x, z):
        r = c[x][z]/q[z]
        return 0 if r == 0 or r > 2 else 1 + (r > 1)

    def group(arr):
        return [[sum((arr[x][z] for z in letters if slot(x, z) == j), F(0))
                 for j in slots] for x in states]

    cm = group(c)
    aa = [group(a[b]) for b in modes]
    # Use deliberately coarse groups and charge their actual diameter.
    groups = [[y for y in states if (cm[y][1] > F(1, 2)) == (cm[x][1] > F(1, 2))]
              for x in states]
    pooled = [[[sum(p[y]*aa[b][y][j] for y in groups[x])/sum(p[y] for y in groups[x])
                for j in slots] for x in states] for b in modes]
    for b, j in product(modes, slots):
        assert sum(p[x]*(pooled[b][x][j] - aa[b][x][j]) for x in states) == 0

    def restore(b, x, z):
        total = F(0)
        for j in slots:
            cj = cm[x][j]
            frac = (c[x][z]/cj if slot(x, z) == j and cj else F(0))
            if not j or not cj:
                frac = q[z]
            total += pooled[b][x][j]*frac
        return total

    out = [[[restore(b, x, z) for z in letters] for x in states] for b in modes]
    original = max(tv(lifted(a, pair, w, letters), ideal(c, pair, letters))
                   for pair in product(states, repeat=2))
    for pair in product(states, repeat=2):
        shared = lifted(pooled, pair, w, slots)
        loss = tv(shared, ideal(cm, pair, slots))
        diameter = sum(max(tv(cm[x], cm[y]) for y in groups[x]) for x in pair)
        assert loss <= original+diameter
        failure = sum(shared[i] for i, vals in enumerate(product(slots, repeat=2))
                      if 0 in vals)
        assert tv(lifted(out, pair, w, letters), ideal(c, pair, letters)) <= loss+failure


if __name__ == "__main__":
    for _ in range(30):
        test()
    print("30 tables, 180 posterior normalizations, 270 pooled masses, 750 pair checks")
