"""Exact geometric fixtures for translations.md on the three-label layer."""
from collections import Counter
from itertools import combinations, product
from math import comb

r, k = 3, 9
edges = tuple(combinations(range(k), 2))
c = comb(r, 2)
counts = Counter()


def pure(mask):
    return tuple(int(i in mask and j in mask) for i, j in edges)


def vector_add(w, v, a, b):
    return tuple(a*x + b*y for x, y in zip(w, v))


def check(w, contact):
    # Read in units of 1/(2c), including the diagonal and mass.
    w = tuple(2*c*x for x in w)
    m = sum(w) // c
    p = tuple(sum(x for e, x in zip(edges, w) if i in e) // (r-1)
              for i in range(k))
    assert sum(p) == r*m
    L = sum(abs(x)+abs(m-x)-m for x in w)
    J = sum(2*abs(x)+2*abs(m-x)-m-abs(2*x-m) for x in p)
    assert J == sum(2*min(abs(x), abs(m-x))+abs(m)-m for x in p)
    assert min(L, J) >= 0 and ((L+J == 0) == contact)
    counts['normals'] += 1
    counts['contacts'] += contact
    if m <= 0:
        counts['nonpositive_mass'] += 1
        assert sum(map(abs, w)) <= L
        return

    assert L == 2*sum(max(0, -x, x-m) for x in w)
    rounded = [i for i, x in enumerate(p) if 2*x > m]
    assert 2*abs(len(rounded)-r)*m <= J
    counts['count_corrections'] += int(len(rounded) != r)
    A = (rounded + [i for i in range(k) if i not in rounded])[:r]
    assert sum(abs(x-m*(i in A)) for i, x in enumerate(p)) <= J
    U = sum(abs(x) for e, x in zip(edges, w) if not set(e) <= set(A))
    V = sum(abs(m-x) for e, x in zip(edges, w) if set(e) <= set(A))
    assert U <= (r-1)*J+2*L and V <= U+L
    assert U+V <= (2*r+3)*(J+L)


masks = tuple(combinations(range(k), r))
rows = tuple(map(pure, masks))
check((0,) * len(edges), True)
for row in rows:
    check(row, True)
    check(tuple(-x for x in row), False)
    # Fixed coordinate perturbations of both signs.
    for e in range(len(edges)):
        for sign in [-1, 1]:
            check(tuple(31*x + sign*(e == f) for f, x in enumerate(row)), False)
for v, w in combinations(rows, 2):
    for a, b in [(1, 1), (111, 1), (1, -1)]:
        check(vector_add(v, w, a, b), False)

# Check every word on every pure row at this size in units of 1/(2c).
for s, t in product(range(2), repeat=2):
    for bits in product(range(2), repeat=k):
        coeff = [2*t*(1-s)+r*(s-t)*(bits[i]+bits[j])+2*c*bits[i]*bits[j]
                 for i, j in edges]
        assert max(map(abs, coeff)) <= 8*c
        for A in masks:
            h = s+1-t+sum(bits[i] for i in A)
            assert sum(coeff[edges.index(e)] for e in combinations(A, 2)) == c*(h-1)*(h-2)
            counts['word_pairings'] += 1
assert counts['count_corrections'] > 0
print(dict(counts))
