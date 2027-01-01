"""Exact tests for the optional facet of the direct mixture family."""
from collections import Counter
from itertools import combinations, product
from math import comb

checks = Counter()


def law():
    r, k = 4, 12
    edges = tuple(combinations(range(k), 2))
    c = comb(r, 2)
    masks = [set(A) for A in combinations(range(k), r) if 0 not in A or 1 in A]
    counts = [sum(i in A and j in A for A in masks) for i, j in edges]
    assert sum(counts) == c*len(masks)
    checks['masks'] = len(masks)
    # mass-one u = numer / M, perturbed off the true mixture face.
    numer = tuple(c*((1 << 40)*x+int(j == 0)) for j, x in enumerate(counts))
    M = (1 << 40)*len(masks)*c+1
    assert sum(numer) == c*M

    def box(a):
        # All but the last coordinate vary by at most 1/(2^20 M).
        # The last coordinate compensates to preserve mass.
        center = (1 << 20)*sum(x*y for x, y in zip(numer, a))
        radius = sum(abs(x-a[-1]) for x in a[:-1])
        return center-radius, center+radius

    # (r-1)(p_0-w_01) is negative throughout the box.
    direction = tuple(int(i == 0)-(r-1)*int(j == 1 and i == 0) for i, j in edges)
    assert sum(x*y for x, y in zip(counts, direction)) == 0
    assert box(direction)[1] < 0
    for s, t, *x in product(range(2), repeat=k+2):
        # The direct word slope scaled by r(r-1).
        a = tuple(2*t*(1-s)+r*(s-t)*(x[i]+x[j])+r*(r-1)*x[i]*x[j]
                  for i, j in edges)
        if not any(a):
            assert (s == t and sum(x) < 2) or (s == 1 and t == 0 and sum(x) == 0)
            checks['zero'] += 1
            continue
        assert sum(u*v for u, v in zip(counts, a)) > 0
        assert box(a)[0] > 0
        checks['strict'] += 1


def crop():
    # The three-axis version of the added summand, independent of the
    # original body. Use units of half a segment, and normalize the height
    # slack by delta. The coefficient of the height in psi is two.
    for values in product(range(3), repeat=9):
        central, plus, minus = values[:3], values[3:6], values[6:]
        height = sum(2-b+c for b, c in zip(plus, minus))
        t = tuple(a+b+c-2 for a, b, c in zip(central, plus, minus))
        psi = 2*height+sum(min(x, 2-x) for x in t)
        assert psi >= height+sum(min(x, 2-x) for x in central)
        corner = height == 0 and 1 not in central
        assert (psi == 0) == corner
        checks['corners' if corner else 'others'] += 1
    # Every nonvertex face of this cube retains its center, independently
    # of which subset of its corners is admitted.
    for t in product(range(3), repeat=3):
        if 1 in t:
            assert sum(min(x, 2-x) for x in t) >= 1
            checks['nonvertices'] += 1


if __name__ == '__main__':
    law()
    crop()
    print(dict(checks))
