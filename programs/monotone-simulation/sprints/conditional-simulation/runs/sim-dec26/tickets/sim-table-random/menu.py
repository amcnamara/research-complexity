"""Finite tests for disjoint successful masks, address guesses and demand thresholds."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod

checks = Counter()


def mask_tests(h, size, a):
    # Mode succeeds if all its labels survive the erasure.
    modes = [frozenset(range(i*size, (i+1)*size)) for i in range(h)]
    labels = frozenset().union(*modes)
    challenges = [frozenset(c) for j in range(h) for c in combinations(labels, j)]
    probabilities = [Q(0) for _ in challenges]
    common = Q(0)
    for k in range(len(labels)+1):
        for word in combinations(labels, k):
            w = frozenset(word)
            mass = a**k*(1-a)**(len(labels)-k)
            intact = [m for m in modes if w.isdisjoint(m)]
            hits = [any(c.isdisjoint(m) for m in intact) for c in challenges]
            assert all(hits) == (len(intact) == h)
            common += mass*all(hits)
            for j, ok in enumerate(hits):
                if ok:
                    probabilities[j] += mass
            checks["masks"] += 1
    chance = (1-a)**size
    assert min(probabilities) == chance
    assert common == chance**h
    checks["challenges"] += len(challenges)


for h, n in ((2, 3), (3, 2), (3, 3), (4, 2)):
    mask_tests(h, n, Q(1, 4))
    mask_tests(h, n, Q(1, 2))

# Guess specifies one link per addressed part or no link. Two in a
# part are automatically incompatible. Independently draw the address
# and orientations.  Test the exact compatibility and hit probabilities.
for width in range(1, 6):
    choices = list(product(range(2), repeat=width))
    for guess in product(range(3), repeat=width):
        c = sum(v != 2 for v in guess)
        compatible = 0
        hit = 0
        for word in choices:
            if any(v != 2 and word[i] != v for i, v in enumerate(guess)):
                continue
            for address in range(width):
                compatible += 1
                hit += guess[address] != 2
        assert Q(compatible, width*len(choices)) == Q(1, 2**c)
        assert Q(hit, width*len(choices)) == Q(c, width*2**c) <= Q(1, 2*width)
        checks["addresses"] += 1

# The j-of-(h+j-1) threshold. If all selected low links are erased,
# an alternative menu can rescue a demand only by guessing j of them.
for h, j in product(range(1, 7), range(1, 5)):
    d = frozenset(range(h+j-1))
    critical = [frozenset(c) for c in combinations(d, h)]
    for k in range(len(d)+1):
        for e in combinations(d, k):
            assert (len(d-set(e)) < j) == any(x <= set(e) for x in critical)
            if k < j:
                assert len(d-(d-set(e))) < j
                checks["blocked_guesses"] += 1
            checks["thresholds"] += 1
    for n in range(h):
        for a in (Q(1, 4), Q(1, 8)):
            i = set(range(n))
            cost = sum(a**len(x-i) for x in critical)
            available = len(d-i)
            miss = sum(comb(available, z)*(1-a)**z*a**(available-z) for z in range(j))
            assert miss <= cost <= len(critical)*a
            checks["cluster"] += 1

# Disjoint failed demands with extra random draws. Check the multiplicative
# expression before the union bound and allow a challenge to split across rows.
for h, width in ((2, 5), (3, 7), (4, 10)):
    for profile in product(range(h), repeat=4):
        if sum(profile) >= h:
            continue
        for a in (Q(1, 3), Q(1, 7)):
            p = prod(1-a**(width-i) for i in profile)
            assert p >= 1-4*a**(width-h+1)
            checks["rows"] += 1
print(dict(checks))
