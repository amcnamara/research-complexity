"""Disjoint pivot segments for shared product signs, over the two-element field."""
from itertools import product
from random import Random


def reserve(columns):
    remaining = set(range(len(columns[0])))
    maps = []
    for a in columns:
        basis = {}

        def reduce_value(t, mask):
            for bit in sorted(basis, reverse=True):
                if t & (1 << bit):
                    u, v = basis[bit]
                    t ^= u
                    mask ^= v
            return t, mask

        pivots = set()
        for i in sorted(remaining):
            v, mask = reduce_value(a[i], 1 << i)
            if v:
                basis[v.bit_length()-1] = v, mask
                pivots.add(i)
        remaining -= pivots
        transforms = {}
        for i in remaining:
            v, mask = reduce_value(a[i], 1 << i)
            assert not v
            transforms[i] = mask
        maps.append(transforms)
    return sorted(remaining), maps


def apply(a, x):
    out = 0
    for i, v in enumerate(a):
        if x & (1 << i):
            out ^= v
    return out


def test(columns):
    h = len(columns)
    b = len(columns[0])
    p = max(v.bit_length() for a in columns for v in a)
    free, maps = reserve(columns)
    assert len(free) >= b-h*p
    touched = 0
    for j, a in enumerate(columns):
        for i in free:
            w = maps[j][i]
            assert not apply(a, w)
            assert {t for t in free if w & (1 << t)} == {i}
        for i in range(b):
            if i in free or not any(maps[j][t] & (1 << i) for t in free):
                continue
            assert not touched & (1 << i)
            touched |= 1 << i
    # A varying auxiliary position is zero in every other column.
    checked = 0
    if h*len(free) <= 14:
        for rows in product(range(1 << len(free)), repeat=h):
            goal = (1 << len(free))-1
            actual = (1 << b)-1
            for j, r in enumerate(rows):
                goal &= r
                x = 0
                for t, i in enumerate(free):
                    if r & (1 << t):
                        x ^= maps[j][i]
                assert not apply(columns[j], x)
                actual &= x
            assert goal.bit_count() == actual.bit_count()
            checked += 1
    return checked


if __name__ == "__main__":
    rng = Random(1220)
    count = instances = 0
    for h, p, b in ((2, 2, 7), (3, 2, 8), (4, 1, 6), (4, 8, 128)):
        for _ in range(40):
            instance = [[rng.randrange(1 << p) for _ in range(b)] for _ in range(h)]
            count += test(instance)
            instances += 1
    print("linear restrictions, complete assignments checked", instances, count)
