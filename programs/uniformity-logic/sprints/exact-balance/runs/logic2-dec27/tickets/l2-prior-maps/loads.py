"""Finite occupancy checks for arbitrary fibre sizes. No inference about priority."""
from collections import Counter
from itertools import combinations, product
from math import comb


def pick(load, m):
    coeff = [1] + [0] * m
    for a in load:
        for j in range(m, 0, -1):
            coeff[j] += a * coeff[j-1]
    return coeff[m]


def metrics(values):
    count = Counter(values)
    pairs = sum(comb(v, 2) for v in count.values())
    lost = len(values) - len(count)
    bad = sum(v for v in count.values() if v >= 2)
    assert lost <= bad <= 2 * lost and lost <= pairs
    return pairs, lost, bad


def exhaustive():
    checks = 0
    for n in range(1, 8):
        for b in range(1, 5):
            for g in product(range(b), repeat=n):
                load = [g.count(i) for i in range(b)]
                for m in range(min(n, b) + 1):
                    c = pick(load, m)
                    assert b**m * c <= comb(b, m) * n**m
                    actual = sum(len(set(t)) == m for t in combinations(g, m))
                    assert c == actual
                    checks += 1
    return checks


def possible(n, b, d, maps, s):
    # Passing is only necessary, even if the criterion is lost images.
    m = d - s
    return b**m * comb(n, d) <= maps * comb(b, m) * n**m * comb(n-m, d-m)


def weak_pair_bound():
    # First n labels of a square array in row order, last row incomplete.
    n, p, d, h = 1103, 257, 64, 4
    assert all(p % v for v in range(2, 17))
    labels = [(i % p, i // p) for i in range(n)]
    support = [x + p*y for x in range(d//2) for y in (0, 1)]
    maps = [[(x + t*y) % p for x, y in labels] for t in range(h)]
    seen = set()
    for t, g in enumerate(maps):
        assert sorted(Counter(g).values()) == [4] * (5*p-n) + [5] * (n-4*p)
        for j in range(p):
            for pair in combinations([i for i, v in enumerate(g) if v == j], 2):
                assert pair not in seen
                seen.add(pair)
        assert metrics([g[i] for i in support]) == (d//2-t, d//2-t, d-2*t)
    return len(seen), [metrics([g[i] for i in support])[2] for g in maps]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    print(exhaustive(), "map and subset-size checks")
    n, b, d, maps = 2048, 128, 128, 16
    first = next(s for s in range(d + 1) if possible(n, b, d, maps, s))
    assert first > 8 and not possible(n, b, d, maps, 8)
    print("First cap not excluded by counting for", (n, b, d, maps), "is", first)
    print("Pairs and counts of nonisolated labels:", weak_pair_bound())
    assert metrics([0]*16 + list(range(1, 49))) == (120, 15, 16)
    assert metrics([i//2 for i in range(30)] + list(range(15, 49))) == (15, 15, 30)
    # A seed tag is essential for translating an expansion count into an average.
    permutations = [[(i+t) % 11 for i in range(11)] for t in range(4)]
    assert all(metrics(v) == (0, 0, 0) for v in permutations)
    assert len({v for g in permutations for v in g}) == 11
    assert len({(t,v) for t, g in enumerate(permutations) for v in g}) == 44
    print("Heavy bin, doubletons and tagged union checked")
