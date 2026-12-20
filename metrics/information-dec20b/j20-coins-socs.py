"""Finite tests of the SOCS reduction, without a numerical PSD-rank estimate."""
from fractions import Fraction as Q
from itertools import combinations, pairwise
from math import comb, prod
from random import Random


def score(t, s):
    return 8 * (t - s) * (t - s - 1) + 1


def paths(d, rng):
    paths = [list(range(d)), rng.sample(range(d), d)]
    edges = {tuple(sorted(e)) for p in paths for e in pairwise(p)}
    return paths, edges


def source():
    d, s = 11, 3
    _, edges = paths(d, Random(11))
    masks = [(1 << a) + (1 << b) for a, b in edges]
    terms = [(8, i | j) for i in masks for j in masks]
    terms += [(-8 * (2*s+1), i) for i in masks]
    terms += [(8*s*(s+1)+1, 0)]
    total = sum(c << (d - m.bit_count()) for c, m in terms)
    mass = Q(0)
    for x in range(1 << d):
        count = sum(x & i == i for i in masks)
        expanded = sum(c for c, m in terms if x & m == m)
        assert score(count, s) == expanded >= 1
        mass += Q(expanded, total)
    assert mass == 1
    return 1 << d, len(terms), total


def matching(edges, left):
    neighbors = {}
    for u, v in edges:
        neighbors.setdefault(u, {u}).add(v)
        neighbors.setdefault(v, {v}).add(u)
    assert max(map(len, neighbors.values())) <= 5
    cross = sorted((u, v) if u in left else (v, u) for u, v in edges
                   if (u in left) != (v in left))
    banned, pairs = set(), []
    for u, v in cross:
        if u not in banned and v not in banned:
            pairs.append((u, v))
            banned.update(neighbors[u] | neighbors[v])
    assert len(pairs)*40 >= len(cross)
    ends = {x for p in pairs for x in p}
    assert len(ends) == 2*len(pairs)
    assert {tuple(sorted(p)) for p in pairs} == {
        (u, v) for u, v in edges if u in ends and v in ends}
    return pairs


def balanced_cuts():
    # For any cut missed by both paths the first path changes < d/20 times.
    # Orient by putting its initial vertex outside the chosen side.
    d = 64
    (_, order), edges = paths(d, Random(47))
    tested = 0
    for k in range(1, (d+19)//20):
        for jumps in combinations(range(1, d), k):
            left = {v for v in range(d) if sum(j <= v for j in jumps) % 2}
            if d <= 3*len(left) <= 2*d:
                changes = sum((a in left) != (b in left) for a, b in pairwise(order))
                assert 20*changes >= d
                tested += 1
    d = 12
    _, edges = paths(d, Random(43))
    for j in range(4, 9):
        for side in combinations(range(d), j):
            assert matching(edges, set(side))
    assert 3**30 > 2**47 and 20**20 < 64*19**19
    return tested, sum(comb(12, k) for k in range(4, 9))


def patterns():
    # Use actual induced edges, with every other bit zero, to evaluate
    # the pinned score. Toy N is taken from the matching itself.
    n = 10
    _, edges = paths(320, Random(20))
    pairs = matching(edges, set(range(160)))[:2*n]
    assert len(pairs) == 2*n
    endpoints = {x for p in pairs for x in p}
    induced = [(a, b) for a, b in edges if a in endpoints and b in endpoints]
    count = 0
    for m in (3, 5):
        h = n - (m - 1)//2
        ones = {x for p in pairs[n:n+h] for x in p}
        for subset in combinations(range(n), m):
            row = ones | {pairs[i][0] for i in subset}
            for x in range(1 << n):
                word = row | {pairs[i][1] for i in range(n) if x >> i & 1}
                t = sum(a in word and b in word for a, b in induced)
                b = sum(x >> i & 1 for i in subset)
                assert score(t, n) == 2*(2*b-m)**2 - 1
                count += 1
    return count


def moments():
    # Lagrange weights from LRS (5.3) at m/2, grouped by Hamming weight.
    for m in range(5, 32, 2):
        w = [prod(Q(m-2*j, 2*(i-j)) for j in range(m+1) if i != j)
             for i in range(m+1)]
        assert sum(w) == 1
        assert all((wi*2**m/comb(m, i))**2 <= m**3 for i, wi in enumerate(w))
        a = [Q((2*i-m)**2, 4) for i in range(m+1)]
        assert sum(u*v for u, v in zip(w, a)) == 0
        z = 1-Q(1, 4*m)
        f = [(v-Q(1, 8))/m**2 for v in a]
        g = [z*t+(1-z)*Q(m, 4*m**2) - (1-z)*Q(1, 8*m**2) for t in f]
        assert 0 < min(f) <= max(f) < 1
        assert sum(u*v for u, v in zip(w, f)) == -Q(1, 8*m*m)
        assert sum(u*v for u, v in zip(w, g)) == -Q(1, 16*m*m)
    return len(range(5, 32, 2))


if __name__ == "__main__":
    print("words, terms, mass denominator", source())
    print("thin cuts tested, balanced matchings", balanced_cuts())
    print("pinned entries", patterns())
    print("odd sizes for moments", moments())
