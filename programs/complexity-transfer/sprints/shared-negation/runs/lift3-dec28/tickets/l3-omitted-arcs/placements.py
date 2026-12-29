"""Endpoint orders, indicator counts and deterministic scale controls."""
from collections import Counter
from itertools import combinations, product
from math import comb, log2, sqrt
from random import Random

from selector import layer
from variation import forbidden, matchings


def earliest(pairs):
    remaining = set(pairs)
    groups = []
    while remaining:
        cut = min(b for a, b in remaining)
        group = [(a, b) for a, b in remaining if a < cut <= b]
        assert group
        groups.append(group)
        remaining.difference_update(group)
    return groups


def partition(pairs):
    # A prefix of endpoints determines a binary interval in a balanced partition.
    blocks = [(0, 2*len(pairs))]
    remaining = set(pairs)
    layers = []
    while remaining:
        membership = {i: j for j, (lo, hi) in enumerate(blocks) for i in range(lo, hi)}
        by_node = Counter(membership[a] for a, b in remaining)
        assert all(membership[a] == membership[b] for a, b in remaining)
        inside = sum(by_node.values())
        joints = sum(comb(c, 2) for c in by_node.values())
        parts = [(lo, (lo+hi)//2, hi) for lo, hi in blocks]
        cut = [(a, b) for a, b in remaining if b >= parts[membership[a]][1] > a]
        used = Counter(membership[a] for a, b in cut)
        assert len(cut) <= inside
        layers.append((inside, joints, list(used.values()), len(by_node)))
        blocks = [(lo, hi) for l, m, h in parts for lo, hi in ((l, m), (m, h)) if lo < hi]
        remaining.difference_update(cut)
    assert sum(sum(b) for _, _, b, _ in layers) == len(pairs)
    return layers


def evaluate(pairs):
    r = len(pairs)
    choices = earliest(pairs)
    k = 2*r
    patterns = [0]
    for group in choices:
        group = sorted(group)
        codes = [sum((x << (k-1-a)) | (y << (k-1-b))
                     for (a, b), x, y in zip(group, u, v))
                 for u in layer(len(group)) for v in product((0, 1), repeat=len(group))]
        patterns = [p | c for c in codes for p in patterns]
    masks = [(1 << (k-1-a), 1 << (k-1-b)) for a, b in pairs]
    assert len(patterns) == len(set(patterns))
    assert all(not forbidden(x, y, masks) for x, y in combinations(sorted(patterns), 2))
    # Independent exhaustive disjointness count.
    w = max(s for s in range(1, r+1) for subset in combinations(pairs, s)
            if all(b < c or d < a for (a, b), (c, d) in combinations(subset, 2)))
    assert w == len(choices)
    if w == r:
        disjoint = [sum((x << (k-1-a)) | (y << (k-1-b))
                        for (a, b), (x, y) in zip(pairs, p))
                    for p in product(((0, 0), (1, 0), (1, 1)), repeat=r)]
        assert len(set(disjoint)) == 3**r
        assert all(not forbidden(x, y, masks) for x, y in combinations(sorted(disjoint), 2))
    return len(patterns)


def finite():
    tested = words = 0
    for r in range(1, 6):
        total = count = joints = 0
        for matching in matchings(list(range(2*r))):
            total += 1
            if r < 5:
                words += evaluate(matching)
            levels = partition(matching)
            if len(levels) > 1:
                count += levels[1][0]
                joints += levels[1][1]
        # At depth one each half has r sites.
        assert count*(2*r-1) == total*2*comb(r, 2)
        assert joints*(2*r-1)*(2*r-3) == total*2*3*comb(r, 4)
        tested += total
    print("endpoint matchings, weighted-list words", tested, words)


def scales():
    rand = Random(20261229)
    for r in (64, 256, 1024, 4096):
        lo = hi = 0
        for _ in range(80):
            order = list(range(2*r))
            rand.shuffle(order)
            pairs = [tuple(sorted(e)) for e in zip(order[::2], order[1::2])]
            levels = partition(pairs)
            lo += max(k for _, _, _, k in levels)
            hi += sum(log2(1+s) for _, _, groups, _ in levels for s in groups)
        print(r, "mean max occupied and mean dyadic log sum divided by sqrt(r)",
              round(lo/80/sqrt(r), 3), round(hi/80/sqrt(r), 3))


if __name__ == "__main__":
    finite()
    scales()
