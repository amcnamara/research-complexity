"""Finite controls for block histograms, affine padding, and interval selection."""
from collections import Counter
from itertools import product


def hull(mask, d):
    points = range(1 << d)
    return frozenset(
        x for x in points
        if all(any((m & (x ^ y)).bit_count() % 2 == 0 for y in points if mask >> y & 1)
               for m in points)
    )


def padding():
    pairs = 0
    for d in range(4):
        masks = range(1 << (1 << d))
        c = 1 << d
        words = []
        for z in masks:
            h = hull(z, d)
            r = max(0, len(h).bit_length() - 1)
            pad = 1 + c * r - len(h) if h else 0
            assert 0 <= pad <= c * d
            words.append((h, pad))
        for z in masks:
            for w in masks:
                if not z & ~w:
                    assert words[z][0] <= words[w][0] and words[z][1] <= words[w][1]
                    pairs += 1

    # Two groups with the same two external edges, separate group markers.
    for x, y in product(range(16), repeat=2):
        left, right = hull(x, 2), hull(y, 2)
        columns = [4 | s for s in left] + [8 | s for s in right]
        span = {0}
        for a in columns:
            span |= {z ^ a for z in span}
        assert (12 in span) == bool(left & right)
    return pairs, 16 ** 2


def histogram():
    # Block i has L_i, R_i joined internally. External slot j=1,2,3
    # connects L_i to R_(i+j) modulo m in the same slot. Internal bit is 3.
    m = 160
    colours = range(2)
    kinds = list(product(colours, range(2), range(3)))
    terminals = [(j % 2, 1, j - 1) for j in (1, 2, 3)]
    pools = {c: iter(range(4 + c, m, 2)) for c in colours}
    slots = {(kind, i): next(pools[kind[0]]) for kind in kinds for i in range(12)}
    centre = sum(1 << x for x in range(8) if x.bit_count() % 2)
    profiles = {}
    imbalanced = set()
    checks = 0
    for x, u in product(range(8), range(10)):
        a = [[1, 1] for _ in range(m)]
        a[0][0] = centre
        for i, (_, side, j) in enumerate(terminals):
            if x >> i & 1:
                a[i+1][side] |= 1 << (1 << j)
        if x.bit_count() == 1:
            imbalanced.add(tuple(sorted(Counter((i % 2, *r) for i, r in enumerate(a)).items())))
        for kind in kinds:
            c, side, j = kind
            for i in range(12):
                if (i < 3 and (not x >> i & 1 or kind == terminals[i])) or i >= 3 + u:
                    continue
                k = slots[kind, i]
                assert k % 2 == c and a[k] == [1, 1]
                a[k][side] |= 1 << (1 << j)
        # True inputs choose one edge, leaving all other addresses zero.
        if x:
            e = (x & -x).bit_length() - 1
            for k, row in enumerate(a):
                for side, w in enumerate(row):
                    bit = 1 << e if (k, side) in [(0, 0), (e+1, 1)] else 0
                    assert w >> bit & 1
        else:
            # Charge L_0. Put slopes one on its three external edges only.
            for k, row in enumerate(a):
                for side, w in enumerate(row):
                    slope = 7 if k == side == 0 else (1 << (k-1) if side and 1 <= k <= 3 else 0)
                    assert all((z & slope).bit_count() % 2 == int(k == side == 0)
                               for z in range(16) if w >> z & 1)
        profile = Counter((i % 2, *r) for i, r in enumerate(a))
        level = x.bit_count() + u
        assert profile == profiles.setdefault(level, profile)
        assert sum(w.bit_count() for r in a for w in r) == 2*m + 3 + len(kinds)*level
        # The four central strings form one affine plane. Each toggle is a line.
        assert sum(w.bit_count().bit_length() - 1 for r in a for w in r) == 2 + len(kinds)*level
        checks += 1
    assert len(imbalanced) == 3
    return checks, len(profiles), len(imbalanced)


def intervals():
    # Boundaries 1,3,5 from two dependent comparisons. The second bit falls once.
    def trace(z):
        first = z >= 3
        second = z >= 5 or (not first and z >= 1)
        return first, second
    assert sum(trace(j) != trace(j+1) for j in range(12)) == 3
    bad = {u for u in range(10) if len({trace(u+j) for j in range(3)}) > 1}
    assert len(bad) <= 2 * 3 and bad != set(range(10))
    # Three boundaries can spoil six offsets with a three-weight window.
    assert all(len({(u+j)//2 for j in range(3)}) > 1 for u in range(6))
    return len(bad), 6


if __name__ == "__main__":
    print("Monotone pairs and group marker tests", padding())
    print("Words, balanced levels, unbalanced singleton profiles", histogram())
    print("Spoiled offsets and tight control", intervals())
