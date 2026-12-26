"""Finite balanced lifts and the multiplicative averaging bound."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb


def subsets(n, k):
    return tuple(frozenset(t) for t in combinations(range(n), k))


checks = Counter()
for d in (2, 4, 6, 8):
    for bit in (0, 1):
        lifts = defaultdict(Counter)
        for live in range(d):
            for fixed in subsets(d, d//2):
                if live not in fixed:
                    image = fixed | ({live} if bit else set())
                    lifts[image][live] += 1
        assert len(lifts) == comb(d, d//2+bit)
        for image, marked in lifts.items():
            assert set(marked.values()) == {1}
            assert set(marked) == {j for j in range(d) if (j in image) == bit}
            checks["lifts"] += 1

# One fixed core, three groups of four, changing only dummy highs with a.
r, d = 3, 4
for g in (1, 2):
    for a in range(min(r, d-g)+1):
        for y in product((0, 1), repeat=r):
            if sum(y) > a + g:
                continue
            need = a + g - sum(y)
            for reserve in subsets(d, a+g):
                for completing in combinations(reserve, need):
                    assert (r*d//2 + sum(y) + r-a + len(completing)
                            == r*d//2 + r+g)
                    checks["extensions"] += 1

# For every conditioned lift, count good marks exactly for masks by their
# data and reserve multiplicities, including masks chosen after the lift.
for d in range(4, 34, 2):
    for a in range(4):
        for g in (1, 2, 3):
            if a+g > d:
                continue
            for bad1, bad2, extra in product(range(d//2+1), repeat=3):
                den = (d//2)**2 * comb(d, a+g)
                num = (d//2-bad1)*(d//2-bad2)*comb(d-extra, a+g)
                budget = bad1 + bad2 + extra
                assert (den-num)*d <= den*(2+a+g)*budget
                checks["loss"] += 1
                if (2+a+g)*budget*2 <= d:
                    assert den <= 2*num
                    checks["half"] += 1

# Each i has its own pair of equally frequent lifts across the same four
# draws. A success restricted to one lift may lose a different draw per i.
options = []
for pair in combinations(range(4), 2):
    for kept in pair:
        options.append({kept})
options.append(set())
for hits in product(options, repeat=4):
    good = sum(bool(h) for h in hits)
    if not good:
        continue
    col = [sum(j in h for h in hits) for j in range(4)]
    assert 4 * max(col) >= good
    checks["averaging"] += 1
    checks["tight"] += 4*max(col) == good
print(dict(checks))
