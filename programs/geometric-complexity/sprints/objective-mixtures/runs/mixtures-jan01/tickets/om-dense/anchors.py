"""Exact checks of the sparse common optimizer in anchors.md."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

from segments import labels, weight


def hit(h):
    return (h-1)*(h-2)//2


def prices(r, t, reverse):
    k = 3*r
    d = comb(k, 2)
    ids = list(range(k))[::(-1 if reverse else 1)]
    pin, left = ids[:2]
    right = ids[-1]
    core = set(ids[:r-1])
    pool = ids[r-1:r-1+t]
    fresh = set(ids[r-1+t:r+1+t])
    rest = set(ids) - core - set(pool) - fresh
    assert right in rest
    anchors = [core | {i} for i in pool]
    eps = F(1, 64*k)
    slots = list(combinations(range(k), 2))
    # Prescribe all signs ahead of varying the endpoint.
    z = [int(not (set(e) <= core or set(e) <= fresh or set(e) <= rest)) for e in slots]
    assert 11*sum(z) <= 8*d
    assert F(101*sum(z), 100*d) + F(1, 100) < F(3, 4)
    assert sum(z) == d-comb(r-1, 2)-comb(len(rest), 2)-1
    rows = bids = losses = 0
    words = [{pin} | {i for j, i in enumerate(pool) if code >> j & 1}
             for code in range(1 << t)]
    for w in words:
        assert all(hit(len(w & a)) == 0 for a in anchors)
    for code in range(1 << t):
        chosen = {i for j, i in enumerate(pool) if code >> j & 1}
        removed = {ids[j+2] for j, i in enumerate(pool) if i in chosen}
        endpoint = chosen | fresh | (core - {pin} - removed)
        assert len(endpoint) == r and pin not in endpoint
        masks = [(a, (1-eps)/t) for a in anchors] + [(endpoint, eps)]
        assert all(left in a and right not in a for a, _ in masks)
        assert len({tuple(sorted(a)) for a, _ in masks}) == t+1
        assert sum(b for _, b in masks) == 1
        p = [sum((b for a, b in masks if i in a), F(0)) for i in range(k)]
        sigma = sum(min(q, 1-q) for q in p) / (2*k)
        weighted = [(a, b*weight(labels(k, a))) for a, b in masks]
        for i in range(k):
            d1 = sum((2*int(i in a)-1)*b for a, b in weighted)
            row = (d1, 2*p[i]-1, p[i]-sigma, 1-p[i]-sigma)
            expect = (i in core, i in core, i in core or i in pool, i not in core)
            assert all(c*(1 if bit else -1) > 0 for c, bit in zip(row, expect))
            bids += 4
        for (i, j), bit in zip(slots, z):
            c = (p[i]+p[j]-3*sum(b for a, b in masks if i in a and j in a))
            assert c*(2*bit-1) >= 0
            assert (c == 0) == (i in rest and j in rest)
            bids += 1
        for w in words:
            target = sum(b*hit(len(w & a)) for a, b in masks)
            assert target == eps*hit(len(w & chosen))
            losses += 1
        rows += 1
    return rows, bids, losses


if __name__ == "__main__":
    results = [prices(r, t, reverse) for r in (8, 9, 10, 12, 14)
               for t in range(4, r//2+1) for reverse in (False, True)]
    print("fixtures, endpoint rows, bids, losses", len(results),
          *map(sum, zip(*results)))
    for r in range(8, 10001):
        d = comb(3*r, 2)
        assert 11*(d-comb(r-1, 2)-comb(2*r-1-r//2, 2)-1) <= 8*d
    print("cap counts", 10001-8)
