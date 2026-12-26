"""Check deletion of arbitrary keys and reuse under layer-preserving images."""
from itertools import product, combinations_with_replacement


def ranks(labels):
    r = [0]
    for a, b in zip(labels, labels[1:]):
        r.append(r[-1] + (a > b))
    return r


def recount():
    cases = 0
    for n in range(2, 8):
        for labels in product(range(2), repeat=n):
            r = ranks(labels)
            # deleted, observed on the layer, retained off the layer
            for statuses in product(range(3), repeat=n):
                layer = [i for i in range(n) if statuses[i] == 1]
                if {labels[i] for i in layer} != {0, 1}:
                    continue
                retained = [i for i in range(n) if statuses[i]]
                local = dict(zip(retained, ranks([labels[i] for i in retained])))
                a = min(r[i] for i in layer if labels[i])
                b = max(r[i] for i in layer if not labels[i])
                for i in layer:
                    if not labels[i] and local[i] == 0:
                        assert r[i] <= a
                    if labels[i] and local[i] == local[retained[-1]]:
                        assert r[i] >= b
                cases += 1
    return cases


def plateaus():
    # Each of two positive and two negative rows increases on a chain.
    # One order, three global runs. Allow the permutation swapping rows
    # within each label. Use the identity alone whenever it suffices.
    levels = 5
    tracks = list(combinations_with_replacement(range(3), levels))
    cases = swaps = 0
    for y1, y2, n1, n2 in product(tracks, repeat=4):
        a = tuple(map(min, y1, y2))
        b = tuple(map(max, n1, n2))
        for first in (True, False):
            bound = a if first else b
            assert all(x <= y for x, y in zip(bound, bound[1:]))
            buckets = [[] for _ in range(3)]
            for i in range(levels):
                valid = min(n1[i], n2[i]) <= a[i] if first else max(y1[i], y2[i]) >= b[i]
                if valid:
                    buckets[bound[i]].append(i)
                    swaps += a[i] < b[i]
            costs = []
            for k, hits in enumerate(buckets):
                if hits:
                    lo, hi = min(hits), max(hits)
                    costs.append(hi-lo+1)
                    for i in range(lo, hi+1):
                        if first:
                            assert min(n1[i], n2[i]) <= k <= a[i]
                        else:
                            assert b[i] <= k <= max(y1[i], y2[i])
            assert sum(map(len, buckets)) <= 3*max(costs, default=0)
            cases += 1
    return cases, swaps


if __name__ == "__main__":
    print("recount", recount())
    print("plateau cases and nontrivial swaps", plateaus())
