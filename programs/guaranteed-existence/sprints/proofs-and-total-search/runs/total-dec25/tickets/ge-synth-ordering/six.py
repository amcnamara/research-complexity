"""Replay Zhang MS §5.1, then test saturation and the 4+1+1 construction."""
from collections import Counter
from itertools import combinations, permutations

from chunks import bitmasks

LABELS = range(1, 7)
PAIRS = list(combinations(LABELS, 2))


def masks(edges):
    pos = sum(1 << PAIRS.index((a, b)) for a, b in edges if a < b)
    neg = sum(1 << PAIRS.index((b, a)) for a, b in edges if a > b)
    return pos, neg


def orbit(positive):
    # Input lists the forward pairs. Reverse each omitted pair.
    edges = {e if e in positive else e[::-1] for e in PAIRS}
    return {sum(1 << i for i, (u, v) in enumerate(PAIRS) if (p[u-1], p[v-1]) in edges)
            for p in permutations(LABELS)}


def dual():
    star = {(1, j) for j in range(2, 7)}
    case3 = {(2, 6), (3, 6)}
    case5 = case3 | {(2, 5)}
    cases = [set(PAIRS), set(PAIRS)-{(1, 3)}, case3, case3 | star, case5,
             case5 | star, {(1, 6), (2, 5), (3, 5), (3, 6), (5, 6)}]
    weights = [0] * (1 << 15)
    for case, value, expected in zip(cases, [1, 4, -1, -1, 1, 1, 1],
                                    [(0, 720), (23, 240), (25, 720), (12, 720),
                                     (314, 144), (140, 144), (154, 720)]):
        points = orbit(case)
        assert (min(points), len(points)) == expected
        for x in points:
            assert weights[x] == 0
            weights[x] = value
    assert sum(weights) == 24*52
    return weights


def responses(weights, edges):
    p, q = masks(edges)
    free = [1 << i for i in range(15) if not (p | q) & (1 << i)]

    def sums(x, width, j):
        if j == len(free):
            yield weights[x], width
            return
        # Identical ternary suffix order in both children. Add for a free bit.
        for (u, d), (v, e) in zip(sums(x | free[j], width+1, j+1),
                                  sums(x, width+1, j+1), strict=True):
            assert d == e
            yield u, d
            yield v, e
            yield u+v, d-1

    result = Counter()
    seen = 0
    for value, d in sums(p, len(edges), 0):
        seen += 1
        assert -24 < value <= 24
        if value == 24:
            result[d] += 1
    assert seen == 3**len(free)
    print(seen, "refinements, tight by degree", dict(sorted(result.items())))
    return result


if __name__ == "__main__":
    w = dual()
    assert responses(w, [(1, j) for j in range(2, 7)]) == {5: 1, 8: 40, 9: 10}
    assert responses(w, [(1, 2), (2, 3), (3, 1)]) == {
        3: 1, 4: 9, 5: 54, 6: 102, 7: 132, 8: 126, 9: 84, 10: 36, 11: 9, 12: 1}
    counts = Counter()
    covered = [0] * len(w)
    for c, p, q in bitmasks([4, 1, 1]):
        assert c == 1
        counts[(p | q).bit_count()] += 1
        value = 0
        for x, weight in enumerate(w):
            if x & p == p and not x & q:
                covered[x] += 1
                value += weight
        assert value == 24
    assert set(covered) == {1}
    assert counts == {4: 8, 5: 4, 6: 16, 7: 8, 8: 16}
    print("mass", sum(w)//24, "unit partition", dict(sorted(counts.items())))
