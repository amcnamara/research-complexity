"""Finite tests of common comparisons, clipped strip records and menu prices.
The marked sets in the schedule test are abstract labels.
"""
from itertools import combinations, combinations_with_replacement, product


def collisions():
    # All maps from three fair bits to three symbols using at most one bit.
    n = 3
    size = 1 << n
    maps = {tuple((b if x >> i & 1 else a) for x in range(size))
            for i, a, b in product(range(n), repeat=3)}
    deps = {f: {i for i in range(n) if any(f[x ^ (1 << i)] != f[x]
                                            for x in range(size))}
            for f in maps}
    assert all(len(s) <= 1 for s in deps.values())
    types = set()
    for f, g in combinations(sorted(maps), 2):
        equal = sum(1 << w for w in range(size) if f[w] == g[w])
        assert equal.bit_count() <= size//2
        if equal:
            types.add((tuple(sorted(deps[f] | deps[g])), equal))
    trials = naive = tight = 0
    for r in range(1, 5):
        for sites in combinations_with_replacement(sorted(types), r):
            width = max(sum(i in s for s, _ in sites) for i in range(n))
            keep = (1 << size) - 1
            used, pivots = set(), set()
            for s, equal in sites:
                keep &= equal
                if used.isdisjoint(s):
                    used.update(s)
                    ok = [x for x in range(size) if equal >> x & 1]
                    pivot = next(i for i in s if all(
                        ((x ^ y) & sum(1 << j for j in s)) != (1 << i)
                        for x, y in combinations(ok, 2)))
                    pivots.add(pivot)
            assert 2*width*len(pivots) >= r
            mask = sum(1 << j for j in pivots)
            projected = {x & ~mask for x in range(size) if keep >> x & 1}
            assert len(projected) == keep.bit_count() <= size >> len(pivots)
            tight += len(projected) == size >> len(pivots)
            naive += keep.bit_count() * (1 << r) > size
            trials += 1
    assert naive and tight
    return len(maps), len(types), trials, tight, naive


def anchors():
    # All incidence patterns hitting each of three targets on five comparisons.
    # At most one exceptional comparison fits the strict budget.
    cases = price = 0
    for pattern in range(1 << 15):
        col = [(pattern >> (3*j)) & 7 for j in range(5)]
        low = min(sum(mask >> i & 1 for mask in col) for i in range(3))
        if not low:
            continue
        p = next(p for p in range(4) if low * (1 << p) >= 5)
        for bad in range(-1, 5):
            for h in (1, 2, 3):
                # Minimize the largest hit count by distributing the incidences.
                cap = max((mask.bit_count()+h-1)//h
                          for j, mask in enumerate(col) if j != bad)
                assert 3 < (cap+1)*h*(1 << p)
                price += cap == 1
                cases += 1
    return cases, price


def windows():
    # Two 6-bit rows. Free sites from the same pair can be opposite.
    # The remaining two sites in row 0 are frozen.
    q, n = 6, 5
    space = range(1 << n)
    rows = (((1, 0), (0, 0), (None, 1), (0, 1), (None, 1), (1, 1)),
            ((2, 0), (3, 0), (4, 0), (4, 1), (2, 1), (3, 1)))

    def truth(desc, pair):
        index, flip = desc
        return tuple(pair[flip ^ (0 if index is None else ((x >> index) & 1))]
                     for x in space)

    big = 10**20
    starts = (-big, -12, -4, 2, 11, big-3)
    limits = (-big+2, big)
    # Portions of the two extreme interpretations on their respective sides.
    spans = [(max(lo, a), min(a+q-1, hi), a)
             for a, lo, hi in [(j, limits[0], -1) for j in starts[:3]] +
             [(j, 0, limits[1]) for j in starts[3:]]]

    def outer(j):
        for k, (lo, hi, a) in enumerate(spans):
            if lo <= j <= hi:
                t = j-a if k % 2 == 0 else a+q-1-j
                return truth(rows[k % 2][t], (j % 3, (j+1) % 3))
        return (j % 4,)*len(space)

    arrays = [[(outer(j)[0], outer(j)[-1]) for j in range(a-q, a+2*q)]
              for _, _, a in spans]
    touched = missed = patches = same = frozen = hidden = 0
    starts_x = sorted({a+i for a in starts for i in range(-10, 11)} | {1000})
    for a, row, rev, variant in product(starts_x, range(2), range(2), range(4)):
        if not (limits[0] <= a <= a+q-1 <= limits[1]):
            continue
        match = next((k for k, (lo, hi, _) in enumerate(spans)
                      if max(a, lo) <= min(a+q-1, hi)), None)
        missed += match is None
        touched += match is not None
        for pos in range(q):
            j = a+pos
            desc = rows[row][q-pos-1 if rev else pos]
            pair = (j % 3, (j+1+variant) % 3)
            signatures = truth(desc, pair)
            different = signatures != outer(j)
            if match is None:
                if len(set(signatures)) > 1:
                    assert different
                    hidden += 1
                continue
            index = j-spans[match][2]+q
            assert 0 <= index < 3*q
            result = list(arrays[match][index])
            if different:
                result = [signatures[0], signatures[-1]]
                patches += 1
            else:
                same += 1
            if desc[0] is None:
                assert result[0] == pair[desc[1]]
                frozen += 1
            else:
                # Check both literal values, independently of any other pair.
                for bit in (0, 1):
                    assert result[bit ^ desc[1]] == pair[bit]
    assert min(touched, missed, patches, same, frozen, hidden) > 0
    return touched, missed, patches, same, frozen, hidden


def last_match():
    # Each label selects h targets. A matched target is always processed last.
    negatives = list(range(16))
    inputs = list(range(32))
    schedule = {x: [z for z in negatives if z != x] + ([x] if x in negatives else [])
                for x in inputs}
    assert all(sorted(line) == negatives for line in schedule.values())
    total = 0
    for p in range(5):
        labels = (1 << p) - 1
        for h in range(1, 18):
            cuts = {x: [z for z in negatives if (z ^ x) & labels == 0][:h]
                    for x in inputs}
            for x in negatives:
                if x in cuts[x]:
                    assert schedule[x][-1] == x
                    for y in inputs:
                        if (y ^ x) & labels == 0:
                            assert x in cuts[y] and x in schedule[y]
            assert sum(x in cuts[x] for x in negatives) == min(16, h*(1 << p))
            total += 1
    return total


if __name__ == "__main__":
    print("maps, events, tests, tight, independent-site failures", collisions())
    print("incidences and menu caps of one", anchors())
    print("covered, uncovered, overrides, exact, frozen, pinned", windows())
    print("menu schedules", last_match())
