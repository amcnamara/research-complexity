"""Small finite checks of separator branches and the deterministic scale charges."""
from functools import cache
from itertools import combinations, product
from random import Random

from placement import pyramid


def branches(n, masks, exhaustive):
    row, children = pyramid(n)
    counts = [0] * 5

    @cache
    def cone(root, available):
        result = {root}
        for i in range(root, len(row)):
            if i in result:
                result.update(v for v in children[i] if v in available)
        return frozenset(result)

    @cache
    def splits(u, region):
        L = max(row[v] for v in region) - row[u]
        if L < 2:
            return ()
        counts[0] += 1
        a, b = row[u] + (L + 2)//3, row[u] + (2*L)//3
        band = [v for v in region if a <= row[v] <= b]
        paths = [frozenset({v}) for v in band if row[v] == a]
        for _ in range(a, b):
            paths = [p | {v} for p in paths for v in children[max(p)] if v in region]
        # Check all shortest separators in this tiny band, and independently
        # compare their size to disjoint path families.
        for m in range(1, len(paths) + 1):
            cuts = [frozenset(c) for c in combinations(band, m)
                    if all(not p.isdisjoint(c) for p in paths)]
            if cuts:
                break
        assert cuts
        assert any(len(set().union(*ps)) == m*(b-a+1)
                   for ps in combinations(paths, m))
        counts[1] += len(cuts)
        counts[2] += sum(len({row[v] for v in c}) > 1 for c in cuts)
        result = []
        for cut in cuts:
            for root in [u, *sorted(cut)]:
                gone = cut if root == u else frozenset()
                new = cone(root, region - gone)
                assert all(v in new or v in gone for y in new
                           for v in children[y] if v in region)
                assert 3*(max(row[v] for v in new) - row[root]) <= 2*L
                result.append((root, new, gone))
                splits(root, new)
        return tuple(result)

    def check(u, region, active):
        assert u in active
        branches = splits(u, region)
        if not branches:
            counts[4] += 1
            assert any(not active.intersection(children[v]) for v in active & region)
        for v, new, gone in branches:
            if v in active and gone.isdisjoint(active):
                assert not any(active.intersection(children[w]) - new for w in new)
                check(v, new, active)

    for mask in masks:
        region = cone(0, frozenset(v for v in range(1, len(row)) if mask >> (v-1) & 1))
        splits(0, region)
        if exhaustive:
            for choices in product((0, 1), repeat=len(region)-1):
                active = {0} | {v for v, yes in zip(sorted(region)[1:], choices) if yes}
                counts[3] += 1
                check(0, region, active)
    return counts


def grouping(rng):
    total = 0
    for step in (1, 2, 3, 5, 8):
        for _ in range(1000):
            widths = []
            for i in range(40):
                lower = 4*max(widths[:i-step+1], default=0) if i >= step else 1
                widths.append(lower*rng.randrange(1, 6))
            thresholds = [rng.randrange(1, 1 << rng.randrange(1, 20)) for _ in widths]
            bucket = {}
            radii = [k*w for k, w in zip(thresholds, widths)]
            for i, R in enumerate(radii):
                bucket.setdefault(R.bit_length()-1, []).append(i)
            classes = [[] for _ in range(4)]
            for a, indices in bucket.items():
                rep = min(indices, key=widths.__getitem__)
                assert sum(thresholds[i] for i in indices) <= 4*step*thresholds[rep]
                classes[a % 4].append(rep)
            chosen = max(classes, key=lambda c: sum(thresholds[i] for i in c))
            assert sum(thresholds) <= 16*step*sum(thresholds[i] for i in chosen)
            assert all(2*min(radii[i], radii[j]) < max(radii[i], radii[j])
                       for i, j in combinations(chosen, 2))
            total += 1
    return total


if __name__ == "__main__":
    print("nontrivial regions, cuts, mixed rows, inputs, terminal branches")
    print("side four:", branches(4, range(2**9), True))
    print("side five:", branches(5, range(2**14), False))
    rng = Random(20261227)
    print("side seven:", branches(7, (rng.getrandbits(27) | rng.getrandbits(27)
                                      for _ in range(1000)), False))
    print("threshold vectors:", grouping(rng))
