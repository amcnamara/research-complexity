"""Exhaustive finite checks of sparse deviations and two-block transcripts."""
from itertools import combinations, product
from collections import Counter
from math import log2


def route_test():
    # Six two-bit blocks. Three permutations with buckets of size three.
    groups = ((0, 1, 2, 3, 4, 5), (0, 2, 4, 1, 3, 5), (0, 3, 5, 1, 2, 4))
    bins = [p[i:i+3] for p in groups for i in (0, 3)]
    neighbors = [tuple(j for j, b in enumerate(bins) if i in b) for i in range(6)]
    routes = {}
    for k in range(5):
        for active in combinations(range(6), k):
            choices = product(*(neighbors[i] for i in active))
            match = next(z for z in choices if len(set(z)) == k)
            routes[active] = dict(zip(match, active))
    yes = set()
    for base in (0, 1):
        for flip in ((), (0, 1), (2, 3), (4, 5)):
            yes.add(tuple(base + 2*(i in flip) for i in range(6)))

    def summary(x):
        return x[0] & 1

    assert all(sum(a != b for a, b in zip(x, y)) <= 4
               for x in yes for y in yes if summary(x) == summary(y))
    counts = Counter()
    for x in product(range(4), repeat=6):
        ref = (summary(x),) * 6
        diff = tuple(i for i in range(6) if x[i] != ref[i])
        if len(diff) > 4:
            answer = False
            counts["overflow"] += 1
        else:
            assignment = routes[diff]
            # Each column query sees this one bit of its whole bucket.
            recovered = list(ref)
            for b, i in assignment.items():
                local = bins[b].index(i)
                def column(j):
                    return tuple((x[a] >> j) & 1 for a in bins[b])[local]
                recovered[i] = column(0) + 2*column(1)
            assert tuple(recovered) == x
            # Keep the set of possible positive extensions for every subtree.
            partials = [{y for y in yes if y[i] == recovered[i]} for i in diff]
            possible = {y for y in yes if all(y[i] == ref[i]
                                               for i in range(6) if i not in diff)}
            separated = bool(possible) and all(partials)
            for part in partials:
                possible.intersection_update(part)
            answer = bool(possible)
            counts["incompatible"] += int(separated and not answer)
            counts["checked"] += 1
        assert answer == (x in yes)
        counts["accepted"] += int(answer)
    assert counts["incompatible"] > 0 and counts["overflow"] > 0
    print("routes", len(routes), "inputs", 4**6, dict(counts))


def rectangles():
    # All partitions via mappings to three names, with repeated labels.
    tests = 0
    for labels in product(range(3), repeat=7):
        force = sum(i == j for i in labels for j in labels)
        assert force * len(set(labels)) >= len(labels)**2
        tests += 1
    print("transcript partitions with names", tests)


def scale():
    for n in (64, 128, 256, 512, 1024):
        b = (n**4) * n.bit_length()
        h = 4 * n**2 * n.bit_length()
        k = 4*h
        # Upper bound on the binary log of the union-bound ratio for j <= k.
        exponent = 5 + 2*log2(b) + log2(k) + log2(b) - n
        if n >= 128:
            assert exponent < -1
        print("n, log ratio upper, address ledger", n, round(exponent, 2),
              round(k*n/b, 4))


if __name__ == "__main__":
    route_test()
    rectangles()
    scale()
