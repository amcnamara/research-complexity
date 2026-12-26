"""Finite checks of conditional survival and the effect of erased blocks."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, exp, log, prod

checks = Counter()


def marks(d, g, c, costs, erased):
    # Count all high-group samples and all choices of a live zero per low group.
    total = comb(d-1, g)*d**len(costs)
    live = sum(min(u) >= c for u in combinations(range(d-1), g))
    keep = sum(all(a[j] >= costs[j] for j in erased)
               for a in product(range(d), repeat=len(costs)))
    actual = Fraction(keep*live, total)
    predicted = Fraction(comb(d-1-c, g), comb(d-1, g))
    predicted *= prod(Fraction(d-costs[j], d) for j in erased)
    assert actual == predicted
    checks["products"] += 1
    if actual and d in costs:
        checks["stable_rescue"] += 1


for d in range(2, 6):
    for g in range(1, d):
        for costs in product(range(d+1), repeat=2):
            for erased in ((), (0,), (1,), (0, 1)):
                for c in range(d):
                    marks(d, g, c, costs, erased)

for w in ((0, .4, .2, .6, 2.), (.2, 1., 2., 1., .8), (5., 3., 0., 0., .1)):
    for b in range(1, 7):
        cross = 0
        for a in product(range(b), repeat=len(w)):
            c = sum(x*y for i, x in enumerate(w) for j, y in enumerate(w)
                    if i != j and a[i] == a[j])
            cross += c
            checks["partitions"] += 1
            if c <= 1:
                sums = [sum(x for x, col in zip(w, a) if col == j) for j in range(b)]
                for g in range(1, b+1):
                    assert sum(sorted(sums, reverse=True)[:g]) <= g + sum(sorted(w, reverse=True)[:g]) + 1e-8
                    checks["worst_erasure"] += 1
        assert abs(cross / b**len(w) - (sum(w)**2-sum(x*x for x in w))/b) < 1e-7

# An arbitrary zero set can be much larger than the gap. The guard
# bounds the number of additional positives needed at the high group.
for r in range(2, 9):
    for a in range(1, r+1):
        for g in range(1, 4):
            for y in range(a, min(a+g, r)+1):
                for clipped in range(y+1):
                    need = a+g-clipped
                    if clipped >= a:
                        assert 0 <= need <= g
                        checks["guarded"] += 1
                    elif need > g:
                        checks["unguarded_overflow"] += 1

# Half-read profiles with many more groups than the erased set.
for scale in range(3, 12):
    length = 2**scale
    gap = scale
    assert (length-2)*log(2) > gap*log(2)
    assert abs(exp(-gap*log(2)) - 2**(-gap)) < 1e-10
    checks["half_profiles"] += 1
print(dict(checks))
