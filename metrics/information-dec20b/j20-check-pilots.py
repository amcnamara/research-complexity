"""Exact copied moments in a sum of independent triangles with overlapping edges."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
from collections import defaultdict


def table(shared):
    # X=0 gives a fair Y, X=+1 or -1 is a deterministic observation.
    # The support graph is connected through X=0. Mask probability 1/5.
    law = defaultdict(F)
    for x, y, t in product([-1, 0, 1], [-1, 1], [0, 1]):
        if x and x != y:
            continue
        p = F(1, 4)*F(1 if t else 4, 5)
        if shared:
            for z in ([-1, 1] if t and not x else [y]):
                law[x, y, z, t, t] += p/(2 if t and not x else 1)
        else:
            for u in [0, 1]:
                law[x, y, y, t, u] += p*F(1 if u else 4, 5)
    assert sum(law.values()) == 1
    return law


def triangle(shared):
    law = table(shared)
    hist = defaultdict(F)
    for rows in product(law, repeat=3):
        x, y, z, t, u = zip(*rows)
        def pairs(v, mask=(1, 1, 1)):
            return sum(v[i]*v[j]*mask[i]*mask[j] for i, j in combinations(range(3), 2))
        q = pairs(x)
        r1, r2 = pairs(y)-q, pairs(z)-q
        d1, d2 = pairs(y, t)-pairs(x, t), pairs(z, u)-pairs(x, u)
        hist[q, r1, r2, d1, d2] += prod(law[row] for row in rows)

    def avg(f):
        return sum(p*f(*v) for v, p in hist.items())

    def moment(*indices):
        return sum(p*prod(v[i] for i in indices) for v, p in hist.items())

    v, mask = F(9, 4), F(1, 25)
    assert all(moment(i) == 0 for i in range(5))
    assert moment(0, 0) == F(3, 4)
    assert all(moment(0, i) == 0 for i in range(1, 5))
    assert moment(1, 1) == moment(2, 2) == v
    assert moment(3, 3) == moment(4, 4) == mask*v
    assert moment(3, 1) == moment(4, 2) == mask*v
    if shared:
        assert moment(3, 2) == moment(4, 1) == moment(3, 4) == 0
        assert moment(1, 2) == 3*((1-F(1, 10))**2-F(1, 4))
    else:
        assert moment(1, 2) == v
        assert moment(3, 4) == mask**2*v
        assert avg(lambda q, r, s, d, e: (d-mask*r)*(e-mask*r)) == 0

    # Shared-site non-Gaussian terms must really be removed in the proof.
    assert moment(3, 3, 3) != 0
    assert avg(lambda q, r, s, d, e: (q+r)**3) == 6
    assert avg(lambda q, r, s, d, e: (q+r)**4) == 21
    assert moment(3, 3, 3, 3)-3*(mask*v)**2 > 0
    print("same set" if shared else "same observation", "atoms", len(hist),
          "D1 cubic", moment(3, 3, 3), "D1-D2 covariance", moment(3, 4))
    return hist


if __name__ == "__main__":
    for shared in [True, False]:
        triangle(shared)
