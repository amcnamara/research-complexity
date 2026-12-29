"""Finite checks of the signed placement count and the least-layer rule."""
from itertools import permutations, product
from random import Random


def placement(arrows, entries, occ, partners, top):
    want = sorted({y for _, y in arrows})
    positions = {s[0] for s, _ in arrows}
    path = any(y in positions for y in want)
    needs = {y: top - int(path and y not in positions) for y in want}
    involved = positions.union(want)
    choices = [[i for i in occ[y] if i[0] == needs[y]] for y in want]
    bound = 0
    for indices in product(*choices):
        if len(set(indices)) < len(indices):
            continue
        count = sum(len(occ[x]) - int(x in needs) for x in involved)
        if len(indices) == 2:
            i, j = indices
            count += bool(entries[i] & entries[j])
        bound += 1 - count

    placed = all(len(occ[x]) == int(x in needs) for x in involved)
    if placed:
        chosen = {y: occ[y][0] for y in want}
        placed = all(i[0] == needs[y] for y, i in chosen.items())
        if len(want) == 2:
            i, j = chosen.values()
            placed &= not (entries[i] & entries[j])
    assert bound <= placed and (bound == 1) == placed
    if placed:
        # For each record, verify simultaneous realization of all its slots.
        for row in {s[:2] for s, _ in arrows}:
            pattern = tuple(sorted((s[2], chosen[y]) for s, y in arrows if s[:2] == row))
            layer = min((i[0] for i in occ[row[0]]), default=top+1)
            assert all(i[0] == layer-1 for _, i in pattern)
            assert pattern in partners
    return placed, bound < 0


def main():
    rng = Random(912050)
    m = 256
    pos = range(9, m+1)
    anchors = {9, 10, 11, 256}
    pool = sorted(set(pos)-anchors)
    counts = [0]*6
    negative = overlaps = deep = 0
    for _ in range(48):
        occ = {x: [] for x in pos}
        entries, menus, partners = {}, {}, set()
        # Any pair of different low-bit words is a translated binary line.
        for layer, r in enumerate((6, 12, 20), 1):
            indices = [(layer, j) for j in range(r)]
            for i in indices:
                entries[i] = frozenset(rng.sample(pool, 2))
                for y in entries[i]:
                    occ[y].append(i)
            menus[layer] = [t for t in permutations(indices, 3)
                            if len(set().union(*(entries[i] for i in t))) == 6]
            for t in menus[layer]:
                partners.update(((i, t[i]),) for i in range(3))
                partners.update(((i, t[i]), (j, t[j])) for i in range(3) for j in range(i+1, 3))
        overlaps += sum(len(row) > 1 for row in occ.values())

        def level(c):
            return 0 if c in anchors else min((i[0] for i in occ[c]), default=4)

        records = {}
        for c, side in product(pos, (0, 1)):
            if level(c) < 2:
                names = (9, 10, 11)
            else:
                t = rng.choice(menus[level(c)-1])
                names = tuple(rng.choice(sorted(entries[i])) for i in t)
            assert len(set(names)) == 3 and all(y in pos and y < m for y in names)
            assert all(level(y) < level(c) or level(c) == level(y) == 0 for y in names)
            records[c, side] = names
        for start in pos:
            region = {start}
            for _ in range(4):
                region = {y for c in region for s in (0, 1) for y in records[c, s]}
            assert region <= anchors
            deep += records[records[start, 1][0], 0][0] not in anchors

        for _ in range(256):
            a, b, c, d = rng.sample(pool, 4)
            tests = [
                [((a, 0, 0), b)],
                [((a, 0, 0), b), ((a, 0, 2), c)],
                [((a, 0, 1), b), ((c, 1, 2), b)],
                [((a, 0, 1), b), ((b, 0, 2), c)],
                [((a, 1, 2), b), ((c, 0, 1), d)],
                [((a, 0, 1), b), ((a, 1, 1), b)],
            ]
            for i, arrows in enumerate(tests):
                hit, neg = placement(arrows, entries, occ, partners, 3)
                counts[i] += hit
                negative += neg

    assert min(counts) > 0 and min(negative, overlaps, deep) > 0
    print("placements per type", counts, "negative counts", negative)
    print("overlapping labels", overlaps, "two steps outside anchors", deep)


if __name__ == "__main__":
    main()
