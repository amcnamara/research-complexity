"""Joint compatibility on four overlapping real sign-function spaces."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import prod

# The tags are x1*x2, x1*x3, their sum and their difference.
directions = [(1, 0), (0, 1), (1, 1), (1, -1)]
# Rows of the inclusion of the two-dimensional relation space.
relations = [(-1, -1), (-1, 1), (1, 0), (0, 1)]
X = list(product([-1, 1], repeat=3))


def tag(d, x):
    return x[0]*(d[0]*x[1]+d[1]*x[2])


def hit(d):
    # Mix the two checks with equal probabilities.
    good_odd = Q(sum(tag(d, x) + tag(d, tuple(-t for t in x)) == 0 for x in X), len(X))
    good_rect = 0
    for x, y, swap in product(X, repeat=3):
        z = tuple(x[i] if t == 1 else y[i] for i, t in enumerate(swap))
        w = tuple(y[i] if t == 1 else x[i] for i, t in enumerate(swap))
        good_rect += tag(d, x)+tag(d, y) == tag(d, z)+tag(d, w)
    return 1 - (good_odd+Q(good_rect, len(X)**3))/2


def det(x, y):
    return x[0]*y[1]-x[1]*y[0]


def stops(s, discrepancy):
    if discrepancy == (0, 0) or s.bit_count() >= 2:
        return True
    return any(s & (1 << j) and det(row, discrepancy) == 0
               for j, row in enumerate(relations))


def fix(s, discrepancy):
    # Return the linear combination of the observed rows giving D.
    coeff = [Q(0)]*4
    if discrepancy == (0, 0):
        return coeff
    seen = [j for j in range(4) if s & (1 << j)]
    i = seen[0]
    x = relations[i]
    if len(seen) == 1:
        j = int(x[0] == 0)
        coeff[i] = Q(discrepancy[j], x[j])
    else:
        j = seen[1]
        y = relations[j]
        coeff[i] = Q(det(discrepancy, y), det(x, y))
        coeff[j] = Q(det(x, discrepancy), det(x, y))
    return coeff


hits = list(map(hit, directions))
mass = {s: prod(p if s & (1 << i) else 1-p for i, p in enumerate(hits))
        for s in range(16)}
assert sum(mass.values()) == 1
assignments = list(product((-1, 0, 1), repeat=4))
errors = [tuple(sum(c*z[j] for c, z in zip(a, relations)) for j in range(2))
          for a in assignments]


@lru_cache(None)
def length(s, discrepancy):
    if stops(s, discrepancy):
        return Q(0)
    repeat = sum(w for z, w in mass.items() if s | z == s)
    return (1 + sum(w*length(s | z, discrepancy)
                    for z, w in mass.items() if s | z != s))/(1-repeat)


count = 0
constant = Q(0)
for s in range(16):
    for a, d in zip(assignments, errors):
        if not stops(s, d):
            continue
        delta = fix(s, d)
        assert all(s & (1 << j) or not val for j, val in enumerate(delta))
        c = [u-v for u, v in zip(a, delta)]
        assert c[2] == c[0]+c[1] and c[3] == c[0]-c[1]
        count += 1
    live = Q(sum(not stops(s, d) for d in errors), len(errors))
    shrinks = sum(w for t, w in mass.items() if min(2, (s | t).bit_count()) > s.bit_count())
    if shrinks:
        constant = max(constant, live/shrinks)
    else:
        assert not live
mean = sum(length(0, d) for d in errors)/len(errors)
assert mean <= 2*constant
print("one-round nonzero probabilities", *hits)
print("compatible repairs", count, "expected rounds", mean, "upper", 2*constant)
