"""Exact finite controls for a regularized leave-one-column-out argument."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt


def omitted(scale):
    # Four distinct atoms with unequal multiplicities. Enumerate the 8 iid
    # columns by multiplicities, then the possible locations of the final column.
    atoms = [(0, 0), (1, 0), (0, scale), (scale, scale)]
    weights = [5, 3, 2, 1]
    all_mass, low_mass = Counter(), Counter()
    for counts in product(range(9), repeat=4):
        if sum(counts) != 8:
            continue
        a = 2 + sum(c*x*x for c, (x, y) in zip(counts, atoms))
        b = sum(c*x*y for c, (x, y) in zip(counts, atoms))
        e = 2 + sum(c*y*y for c, (x, y) in zip(counts, atoms))
        det = a*e-b*b
        mass = 1
        left = 8
        for c, weight in zip(counts, weights):
            mass *= comb(left, c)*weight**c
            left -= c
        all_mass[det] += mass
        good = 0
        for c, (x, y) in zip(counts, atoms):
            if not c:
                continue
            num = e*x*x-2*b*x*y+a*y*y
            old = (a-x*x)*(e-y*y)-(b-x*y)**2
            assert 0 < old <= det and old+num == det
            assert (2*num <= det) == (num <= old)
            if num <= old:
                good += c
                low_mass[det] += F(mass*c, 8)
        assert good >= 4
    total = hit = 0
    for t in sorted(all_mass):
        total += all_mass[t]
        hit += low_mass[t]
        assert total <= 2*hit
    assert total == sum(weights)**8
    print("determinant thresholds", scale.bit_length(), len(all_mass))


def boundary(m, r):
    """The Gaussian approximation cannot ignore atoms at fixed small sizes."""
    w = isqrt(m*r)
    assert w*w == m*r
    sums = {2*i-r: comb(r, i) for i in range(r+1)}
    scores = Counter()
    for a, b in product(sums, repeat=2):
        scores[a*b] += sums[a]*sums[b]
    d = Counter({0: 1})
    for _ in range(m):
        nxt = Counter()
        for t, weight in d.items():
            for u, copies in scores.items():
                nxt[t+u] += weight*copies
        d = nxt
    z = 2**(2*m*r)
    inside = sum(c for t, c in d.items() if abs(t) <= w)
    atoms = d[-w]+d[w]
    assert sum(d.values()) == z and d[(m*r)%2] > 0 and 0 < atoms < inside
    # In the limit of vanishing smoothing the new weight halves on boundary.
    tv = F(atoms*(inside-atoms), inside*(2*inside-atoms))
    print("m,r,w,relative endpoint mass, limiting smoothing TV", m, r, w,
          float(F(atoms, inside)), float(tv))


if __name__ == "__main__":
    for s in (1, 7, 2**257):
        omitted(s)
    for m, r in ((3, 3), (4, 4), (4, 16), (16, 4), (5, 5), (9, 9)):
        boundary(m, r)
