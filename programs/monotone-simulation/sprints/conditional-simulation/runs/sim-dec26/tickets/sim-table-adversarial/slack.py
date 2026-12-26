"""Exact finite controls on the block count and the separated-set example."""
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random

rng = Random(780232)
counts = Counter()
# Use 6 instead of 2e to check a rational specialization of (51).
for g, s, w in product(range(1, 13), range(6), (1, 2, 3, 8, 21)):
    b = g*w*(6*w)**((g+s)//(s+1))
    q = sum(comb(b, j) for j in range(g+1))
    assert q*g**g <= (3*b)**g
    assert 2**g * q * (g*w)**(g+s+1) <= b**(g+s+1)
    counts["upper"] += 1


def test(n, alphabet, s, l, colors):
    g = n+1
    t = s+2
    assert 4*(g+s) <= 5*n and l > (t-1)*colors
    labels = tuple(range(n*alphabet))
    tail = tuple(range(len(labels), len(labels)+l))
    tails = list(map(frozenset, combinations(tail, t)))
    words = []
    for _ in range(50000):
        seq = frozenset(j*alphabet+rng.randrange(alphabet) for j in range(n))
        if all(2*len(seq | old) >= 3*n for old in words):
            words.append(seq)
        if len(words) == len(tails):
            break
    assert len(words) == len(tails)
    bad = dict(zip(words, tails))
    assert all(len(x | y) == g+s+1 for x, y in bad.items())

    def verify(i):
        few = [x for x in words if 8*len(x-i) < n]
        assert len(few) <= 1
        # Weights are scaled by n.
        extra = None
        if few:
            x = few[0]
            extra = min((x | bad[x])-i)
            counts["exception"] += 1
        assert 8*len(set(labels)-i) + n*len(few) <= (8*alphabet+1)*n
        for x, y in bad.items():
            assert 8*len(x-i)+n*(extra in x | y) >= n
        counts["challenges"] += 1

    universe = labels+tail
    if n == 4:
        for size in range(g+s+1):
            for seq in combinations(universe, size):
                verify(frozenset(seq))
    else:
        for _ in range(1000):
            verify(frozenset(rng.sample(universe, g+s)))
        for x, y in bad.items():
            for z in x | y:
                verify((x | y)-{z})
    if colors <= g:
        assignments = product(range(colors), repeat=l)
    else:
        assignments = [rng.choices(range(colors), k=l) for _ in range(2000)]
        assignments += [list(range(colors)) + [b] for b in range(colors)]
    for assignment in assignments:
        hits = {b: set() for b in assignment}
        for z, b in zip(tail, assignment):
            hits[b].add(z)
        x, y = next((x, y) for x, y in bad.items() if any(y <= h for h in hits.values()))
        # All assignments on word labels use at most n colours there.
        assert n+len({assignment[z-len(labels)] for z in y}) <= g
        counts["tail_assignments"] += 1
        counts["wide"] += colors > g


test(4, 3, 0, 3, 2)
test(8, 4, 1, 5, 2)
test(16, 5, 2, 7, 2)
test(16, 7, 1, 9, 4)
test(8, 8, 0, 12, 11)
print(dict(counts))
