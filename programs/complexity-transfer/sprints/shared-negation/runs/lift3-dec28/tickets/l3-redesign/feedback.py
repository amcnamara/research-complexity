"""Exact local checks for feedback.md. No random sampling or graph construction."""

from fractions import Fraction as Q
from itertools import combinations, product

POINTS = range(16)
FULL = (1 << 16) - 1
FLATS = [
    sum(1 << x for x in POINTS if (x & normal).bit_count() % 2 == side)
    for normal in range(1, 16) for side in range(2)
]


def point_test():
    # All choices of the one-set of a signal on the sixteen points.
    tight = []
    for mask in range(1, FULL + 1):
        opposites = sum(not (mask & h) for h in FLATS)
        area = mask.bit_count() * opposites
        assert area <= 15
        if area == 15:
            tight.append(mask)
    assert tight == [1 << i for i in POINTS]
    closed = {FULL}
    for h in FLATS:
        closed.update([z & h for z in closed])
    assert len(closed) == 308
    assert all(any((x >> i ^ y >> i) & 1 for i in POINTS)
               for x, y in combinations(closed, 2))
    print("point sets, tight, flats including empty:", FULL, len(tight), len(closed))


def weights():
    assert 5**25 > 2**58  # log2(5/4) > 8/25
    count = 0
    for t in range(1, 7):
        for hs in product(range(1, 5), repeat=t):
            z = sum(2**h - 1 for h in hs)
            if t == 1:
                w = Q(z * 2**(4-hs[0]), 15)
                assert w <= 1 and (w == 1) == (hs[0] == 4)
            else:
                ratio = Q(z, 2**sum(hs))
                assert ratio <= Q(t, 2**t)
                assert Q(96, 75) * Q(5, 4)**t * ratio <= 1
                assert Q(16, 15) * ratio < 1  # unconditioned equality test
            count += 1
    for i in range(1001):
        u = Q(i, 1000)
        assert Q(9, 5)*(1-u)**2 - (1-Q(6, 5)*u) == Q(1, 5)*(3*u-2)**2
    print("codimension lists, marginal samples:", count, 1001)


def clean(points):
    """Condition on any heavy projection. Track the exact potential."""
    while points:
        d = len(points[0])
        for t in range(1, d + 1):
            for idx in combinations(range(d), t):
                fibers = {}
                for p in points:
                    key = tuple(p[i] for i in idx)
                    fibers.setdefault(key, []).append(tuple(p[i] for i in range(d) if i not in idx))
                best = max(fibers.values(), key=len)
                if len(best) * 64**t > len(points) * 5**t:
                    assert Q(len(best), 16**(d-t)) > Q(len(points), 16**d)*Q(5, 4)**t
                    points = best
                    break
            else:
                continue
            break
        else:
            return points


def fibers():
    cases = 0
    retained = 0
    # Each law includes rare and/or correlated coordinates.
    for s in range(1, 17):
        for a in (0, 1, 7, 15):
            family = [(i, j) for i, j in product(POINTS, repeat=2)
                      if (i ^ (j & a)) < s]
            pts = clean(family)
            d = len(pts[0])
            cases += 1
            retained += d
            if not d:
                continue
            marg = [[Q(sum(p[i] == x for p in pts), len(pts)) for x in POINTS]
                    for i in range(d)]
            for row in marg:
                assert max(row) <= Q(5, 64)
                assert all(any(row[x] and (h >> x & 1) for x in POINTS) for h in FLATS)
            # Each maximal rectangle is a product of flats. Sample all
            # singletons and hyperplanes as projection sets, plus full.
            shapes = [FULL, *FLATS, *(1 << x for x in POINTS)]
            counts = {h: sum(not h & g for g in FLATS) for h in shapes}
            for box in product(shapes, repeat=d):
                n = sum(counts[h] for h in box)
                if not n:
                    continue
                weight = Q()
                for p in pts:
                    if all(h >> x & 1 for h, x in zip(box, p)):
                        weight += sum(Q(counts[h], 15*len(pts)) / max(Q(5, 96), marg[i][p[i]])
                                      for i, h in enumerate(box) if counts[h])
                assert weight <= 1
    print("feedback classes, retained coordinates:", cases, retained)


def local_negative():
    # One star inside K5, any location of the odd singleton. For p outside
    # the hyperplane take its normal as slope on the four edges. The offset
    # demands are even, solved here on the same star.
    count = 0
    for c, p, mask in product(range(5), POINTS, range(1, 16)):
        b = 1 ^ ((p & mask).bit_count() & 1)
        offsets = [(c == j+1) ^ ((mask & p) >> j & 1) for j in range(4)]
        for x in POINTS:
            allowed = (x & mask).bit_count() % 2 == b
            assert allowed == (((x & mask).bit_count() + sum(offsets)) % 2 == (c == 0))
        for j in range(4):
            assert (offsets[j] ^ ((p & mask) >> j & 1)) == (c == j+1)
        count += 1
    print("incompatible stars with common tables:", count)


if __name__ == "__main__":
    point_test()
    weights()
    fibers()
    local_negative()
