"""Four-bit check and small order controls for mixed.md."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as Q
from math import prod


X = range(16)
SUB = range(1, 1 << 16)
HALF = [sum(1 << x for x in X if (x & d).bit_count() & 1) for d in X]
KEEP = [65535 ^ HALF[1 << j] for j in range(4)]


def active_dimension(s):
    """Translate the test point to zero. The hyperplanes missing it are HALF[d]."""
    span = {0}
    for d in range(1, 16):
        if all(s & HALF[d] & side for side in KEEP):
            span |= {d ^ y for y in span}
    return len(span).bit_length() - 1


def table():
    rank = {s: active_dimension(s) for s in SUB if s & 1}
    sizes = Counter()
    shapes = Counter()
    # All nonempty projections with all possible distinguished points.
    for s in SUB:
        points = [x for x in X if s >> x & 1]
        dims = [rank[sum(1 << (x ^ p) for x in points)] for p in points]
        if max(dims) == 0:
            sizes[len(points)] += 1
        if len(points) <= 6:
            kind = 'small'
        elif min(dims) >= 3:
            kind = 'rank'
        else:
            assert sum(z != 4 for z in dims) <= 2
            kind = 'tag'
        shapes[kind] += 1
    assert sizes == {1: 16, 2: 120, 3: 160, 4: 56}
    print('projections:', dict(shapes), 'without external helpers:', dict(sizes))


def directions():
    # Each split of an independent list of d witnesses fixes d equations
    # in total across the two orders.
    cases = 0
    for d in (3, 4):
        for normals in combinations(range(1, 16), d):
            code = [tuple((x & mask).bit_count() & 1 for mask in normals) for x in X]
            if len(set(code)) != 1 << d:
                continue
            for idx in range(1 << d):
                pref = Counter(tuple(z[j] for j in range(d) if idx >> j & 1) for z in code)
                suff = Counter(tuple(z[j] for j in range(d) if not idx >> j & 1) for z in code)
                assert max(pref.values()) * max(suff.values()) == 1 << (8-d)
                cases += 1
    print('two-order splits:', cases)


def tree():
    # Irregular fibers and inverse branch product weights.
    total = 0
    for s in range(1, 1 << 9):
        matches = [p for i, p in enumerate(product(range(3), repeat=2)) if s >> i & 1]
        orders = []
        for side in (0, 1):
            q = [p[::1-2*side] for p in matches]
            degrees = [len(set(x[0] for x in q)) * sum(y[0] == p[0] for y in q) for p in q]
            assert sum(Q(1, n) for n in degrees) == 1
            orders.append(degrees)
        assert len(matches)**2 <= max(prod(row) for row in zip(*orders))
        total += 1
    print('paired trees:', total)


if __name__ == '__main__':
    table()
    directions()
    tree()
