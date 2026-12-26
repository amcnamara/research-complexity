"""Exact finite checks of random demands and the fixed-menu lower bound."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from random import Random

tests = Counter()


def compositions(n, b):
    if b == 1:
        yield (n,)
    else:
        for j in range(n+1):
            for rest in compositions(n-j, b-1):
                yield (j,)+rest


def few_colors(classes, h, g):
    # Coefficient of z^h with at most g nonconstant factors chosen in
    # the product of (1 + y ((1+z)^a-1)) over class sizes a.
    current = {(0, 0): 1}
    for a in classes:
        nxt = Counter()
        for (size, used), value in current.items():
            for j in range(min(a, h-size)+1):
                if used + (j > 0) <= g:
                    nxt[size+j, used + (j > 0)] += value*comb(a, j)
        current = nxt
    return sum(current[h, j] for j in range(g+1))


for n in range(3, 11):
    for b in range(2, 5):
        balanced = tuple(n//b + (j < n % b) for j in range(b))
        for h in range(2, min(5, n)+1):
            for g in range(1, min(b, h)):
                target = few_colors(balanced, h, g)
                for cls in compositions(n, b):
                    got = few_colors(cls, h, g)
                    assert got >= target
                    tests["balanced_min"] += 1
                    if max(cls)-min(cls) >= 2:
                        new = list(cls)
                        new[cls.index(max(cls))] -= 1
                        new[cls.index(min(cls))] += 1
                        assert few_colors(new, h, g) <= got
                        tests["smoothing"] += 1

for h in range(2, 11):
    for g in range(1, h):
        for b in (2*g*g+1, 3*g*g+2, 4*g*g+3):
            a = h**3
            # Draw g different colours, then stick to them.
            chance = Q(1)
            for j in range(h):
                possible = (b-j)*a if j < g else g*a-j
                chance *= Q(possible, b*a-j)
            if b >= 4*g*g:
                assert 2*chance >= Q(g, b)**(h-g)
                tests["prefix"] += 1

for n in range(4, 12):
    for h in range(2, min(n, 6)+1):
        edges = list(map(frozenset, combinations(range(n), h)))
        for j in range(h):
            i = set(range(j))
            for a in (Q(1, 2), Q(1, 4), Q(1, 7)):
                mean = sum(a**len(e-i) for e in edges)/len(edges)
                assert mean <= a**h * (1+(1/a-1)*Q(h, n))**j
                tests["expectation"] += 1


def instance(n, b, g, h, a, trials):
    # Use a fixed family of h-sets. Check every challenge, then every
    # assignment of at most b colours on the active labels.
    rng = Random(300193+n)
    edges = list(map(frozenset, combinations(range(n), h)))
    family = set(rng.sample(edges, trials))
    ground = frozenset(range(n))
    for j in range(h):
        for i in map(frozenset, combinations(ground, j)):
            bound = sum(a**len(e-i) for e in family)
            assert bound <= Q(1, 2)
            failure = Q(0)
            for size in range(n-j+1):
                for t in map(frozenset, combinations(ground-i, size)):
                    if any(e <= (t | i) for e in family):
                        failure += a**size*(1-a)**(n-j-size)
            assert failure <= bound
            tests["law"] += 1
    for word in product(range(b), repeat=n):
        assert any(len({word[j] for j in e}) <= g for e in family)
        tests["blocked"] += 1


instance(5, 2, 1, 2, Q(1, 16), 9)
instance(7, 3, 2, 3, Q(1, 32), 11)
instance(8, 3, 2, 4, Q(1, 64), 39)
instance(8, 4, 3, 5, Q(1, 64), 24)
print(dict(tests))
