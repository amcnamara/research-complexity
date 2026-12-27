"""Finite controls for mixed-error chains. Run with python3 -B."""
from itertools import combinations, product


def prepare(s, masks, r, bound, threshold):
    # Remaining sizes only decrease, so one pass in public order suffices.
    u, names, hits = 0, [], []
    for g in masks:
        if (g & ~u).bit_count() >= bound and (g & s).bit_count() < threshold:
            names.append(g)
            u |= g
            hits.append(g & s)
    assert len(names) <= r // bound
    assert all(h.bit_count() < threshold for h in hits)
    union_hits = 0
    for h in hits:
        union_hits |= h
    assert union_hits == u & s
    return u, union_hits


def small_masks():
    # Every family on four indices, including the empty family and empty set.
    r, bound, threshold = 4, 2, 2
    count = [0, 0, 0]
    for code in range(1 << (1 << r)):
        masks = [g for g in range(1 << r) if code >> g & 1]
        for s in range(1 << r):
            u, known = prepare(s, masks, r, bound, threshold)
            for g in masks:
                if not (s & g):
                    continue
                if known & g:
                    count[0] += 1
                elif (g & ~u).bit_count() >= bound:
                    assert (s & g).bit_count() >= threshold
                    # Exact miss probability for four uniform independent draws.
                    assert 16 * (r - (s & g).bit_count()) ** 4 <= r**4
                    count[1] += 1
                else:
                    assert (g & s) & ~u == (g & s)
                    count[2] += 1
    assert min(count) > 0
    return tuple(count)


def overlaps():
    # All undirected overlap graphs with loops on four tiles. All comparisons
    # at tiles outside the supplier mask may be wrong, even on their loops.
    tiles = range(4)
    loops = [(i, i) for i in tiles]
    pairs = list(combinations(tiles, 2))
    cases = naive = 0
    for graph in range(1 << len(pairs)):
        edges = loops + [e for j, e in enumerate(pairs) if (graph >> j) & 1]
        for good in range(1, 16):
            free = [(i, j) for i, j in edges if not (good & ((1 << i) | (1 << j)))]
            for true in (0, 1):
                for rest in product((0, 1), repeat=len(free)):
                    scores = dict.fromkeys(edges, true)
                    scores.update(zip(free, rest))
                    keep = 15
                    for (i, j), value in scores.items():
                        for v in (i, j):
                            if scores[v, v] != value:
                                keep &= ~(1 << v)
                    assert good & keep == good
                    for i, j in edges:
                        for x, y in ((i, j), (j, i)):
                            if (good >> x) & 1:
                                if (keep >> y) & 1:
                                    assert scores[y, y] == true
                                elif y < x and scores[y, y] != true:
                                    naive += 1
                    cases += 1
    assert naive > 0
    return cases, naive


def labels():
    count = 0
    for bits in product((0, 1), repeat=4):
        contests = [(i, j) for i, j in combinations(range(4), 2) if bits[i] != bits[j]]
        for actual in range(4):
            free = [e for e in contests if actual not in e]
            for choices in product(*free):
                out = set(choices)
                for i, j in contests:
                    if actual in (i, j):
                        out.add(j if actual == i else i)
                left = [j for j in range(4) if j not in out]
                assert actual in left and all(bits[j] == bits[actual] for j in left)
                count += 1
    return count


if __name__ == "__main__":
    print("known, dense, residual", small_masks())
    print("overlap cases, wrong naive choices", overlaps())
    print("four-label trials", labels())
