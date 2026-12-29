"""A tiny fork with cut groups, arbitrary padding edits and raw probes.

All objects are physical edge addresses in this toy. No lifting is invoked.
"""
from itertools import product
from random import Random

RANDOM = Random(2548)
EDGES = [(0, 1), (1, 3), (1, 2), (2, 6), (2, 9),
         (3, 4), (4, 5), (6, 7), (7, 8), (9, 10), (10, 11)]
INC = [sum(1 << i for i, e in enumerate(EDGES) if v in e) for v in range(12)]
BRANCH = (3, 6, 9)
ALL = [tuple(z for z in range(1 << len(EDGES)) if z & ~mask == 0) for mask in INC]


def lists(x):
    return [{1}, {z for z in ALL[1] if z.bit_count() % 2 == 0}, {0, INC[2]}] + [
        {0, INC[i]} if x >> (i-3) & 1 else {0} for i in range(3, 12)]


def affine(values):
    if not values:
        return values
    a = min(values)
    result = {a}
    for v in values:
        result |= {x ^ v ^ a for x in result}
    return result


def group_hull(stars, group):
    region = 0
    for u in group:
        region ^= INC[u]
    boundary = set()
    for choice in product(*(stars[u] for u in group)):
        z = 0
        for v in choice:
            z ^= v
        if not z & ~region:
            boundary.add(z)
    return affine(boundary)


def matched(hulls):
    # Independent check via sets of achievable boundary parities.
    accum = {0}
    for h in hulls:
        accum = {x ^ y for x in accum for y in h}
    return 0 in accum


def in_span(columns, target):
    # Tiny exhaustive XOR closure.
    space = {0}
    for z in columns:
        space |= {x ^ z for x in space}
    return target in space


def trial(start, hulls, groups, crossing):
    # The first internal trial crossing determines activation for every
    # all-enabled local assignment, even with the demand edge internal.
    mask = (3 << (5 + 2 * BRANCH.index(start))) & crossing
    assert mask
    first = mask & -mask
    touched = {groups[u] for u in range(start, start+3)}
    images = {g: {x & mask for x in hulls[g]} for g in touched}
    root = groups[start]
    images[root] = {x for x in images[root] if x & first}
    return matched(images.values())


def test(stars, partition):
    groups = {u: i for i, part in enumerate(partition) for u in part}
    crossing = sum(1 << i for i, (u, v) in enumerate(EDGES) if groups[u] != groups[v])
    hulls = [group_hull(stars, part) for part in partition]
    if not all(hulls):
        return False, False, False, False
    full = matched(hulls)
    r, left, d = [trial(s, hulls, groups, crossing) for s in BRANCH]
    channels = r or (left and d)

    # Reference sends one down the left and data arms. All data-internal
    # crossings are initially zero. One target per group, including the one
    # bearing the demand endpoint, even if its core edge is internal.
    ref = sum(1 << i for i in (0, 2, 3, 4, 7, 8))
    data = {groups[u] for u in (9, 10, 11)}
    witnesses = []
    for i, part in enumerate(partition):
        group_bit = 1 << (i+11)
        scope = data if i == groups[9] else {i}
        fixed = 0
        for u in part:
            fixed ^= INC[u] & ref
        witnesses.append(in_span((z | 1 << (j+11) for j in scope for z in hulls[j]),
                                 group_bit | fixed))
    pos = all(witnesses)
    # Fixed slope to the last right leaf and to the data demand. Free
    # internal data slopes cover every possible failed data position.
    fixed = sum(1 << i for i in (0, 1, 2, 4, 5, 6))
    veto = any(all(((z & (fixed | i << 9)).bit_count() % 2 == (j == groups[0]))
                   for j, h in enumerate(hulls) for z in h) for i in range(4))
    assert not pos or full
    assert not veto or not full
    return full, channels, pos, not veto


def ranks(stars, part, start, intrinsic):
    # Entire edges of a trial, dropping its unit. A possible grouping can
    # meet both outputs of the demand split and block one unit locally.
    nodes = set(range(start, start+3))
    mask = 3 << (5 + 2 * BRANCH.index(start))
    full = seen = 0
    for group in part:
        region = nodes.intersection(group) if intrinsic else group
        points = group_hull(stars, region)
        image = {z & mask for z in points}
        assert points
        full += len(points).bit_length()-1
        seen += len(image).bit_length()-1
    return full, seen


def offsets(parts):
    count = loss = constant = order = 0
    for part in parts:
        for start in BRANCH:
            exterior = set()
            slack = {}
            for x in range(512):
                stars = lists(x)
                rank, projected = ranks(stars, part, start, False)
                _, free = ranks(stars, part, start, True)
                assert projected <= free <= projected + 1
                loss += free - projected
                slack[x] = rank - projected
                count += 1
                select = ((start == 3 and x >> 3 == 0) or
                          (start == 6 and x & 455 == 448) or
                          (start == 9 and x & 63 == 56))
                if select:
                    assert free == projected
                    exterior.add(rank - free)
                    constant += 1
            assert len(exterior) == 1
            for x, d in slack.items():
                for i in range(9):
                    assert d <= slack[x | (1 << i)]
                    order += 1
    assert loss
    print("rank comparisons", count, "one-unit losses", loss,
          "fixed receiver probes", constant, "kernel orders", order)


def main():
    parts = [tuple((u,) for u in range(12)),
             ((0, 1), (2, 9), (10, 6), (4, 7), (8, 3), (5, 11))]
    for _ in range(12):
        vertices = list(range(12))
        RANDOM.shuffle(vertices)
        parts.append(tuple(zip(vertices[::2], vertices[1::2])))
    # Three vertices here, with at most two of each trial. No trial
    # can realize demand inside this group alone.
    parts.append(((2, 6, 9), (1, 3), (0, 4), (5, 7), (8, 10), (11,)))
    offsets(parts)
    n = plus = minus = mismatch = arbitrary = 0
    for part in parts:
        for x in range(512):
            stars = lists(x)
            r, left, d = [(x >> i & 7) == 7 for i in (0, 3, 6)]
            ans = r or (left and d)
            f, t, a, c = test(stars, part)
            assert f == t == ans
            if left and d:
                assert a
            if not (x & 4) and not d:
                assert not c
            n += 1
            for _ in range(2):
                altered = []
                for i, menu in enumerate(stars):
                    # True words expand. False words shrink, including
                    # changes coupled at vertices of the same group.
                    if ans:
                        altered.append(menu | {z for z in ALL[i] if RANDOM.randrange(4) == 0})
                    else:
                        altered.append({z for z in menu if z == 0 or RANDOM.randrange(7)})
                f, t, a, c = test(altered, part)
                assert f == t == ans
                if left and d:
                    assert a
                    plus += 1
                if not (x & 4) and not d:
                    assert not c
                    minus += 1
            free = [{z for z in choices if RANDOM.randrange(3)} for choices in ALL]
            f, t, a, c = test(free, part)
            mismatch += int(f != t)
            arbitrary += 1
    assert mismatch
    print("partitions", len(parts), "full cube", n, "closure probes", 2*n,
          "primal", plus, "dual", minus, "arbitrary probes", arbitrary,
          "outside disagreement", mismatch)


if __name__ == "__main__":
    main()
