"""Finite checks of the external populations and of the colour factor in marks.md."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial


def edges(n):
    return set(combinations(range(n), 2))


def pieces():
    outer = {(i, i + 1) for i in range(7)} | {(0, 7)}
    wagner = outer | {(i, i + 4) for i in range(4)}
    diamond = edges(4) - {(2, 3)}
    pair = diamond | {(i + 4, j + 4) for i, j in diamond} | {(2, 6), (3, 7)}
    return wagner, pair


def edge_type(graph, v, w):
    if v == w:
        return 0
    return 1 if (min(v, w), max(v, w)) in graph else 2


def test_atoms(graph, target):
    # With one pebble fixed, match the three cells used in the hand argument.
    for x, y in product(range(8), repeat=2):
        order = lambda g, v: sorted(range(8), key=lambda z: edge_type(g, v, z))
        f = dict(zip(order(graph, x), order(target, y)))
        assert len(f) == len(set(f.values())) == 8
        assert all(edge_type(graph, x, z) == edge_type(target, y, f[z]) for z in f)


def test_pieces():
    a, b = pieces()
    for graph, expected in [(a, 0), (b, 8)]:
        reached = {0}
        while True:
            more = {i for e in graph if reached.intersection(e) for i in e} - reached
            if not more:
                break
            reached.update(more)
        assert reached == set(range(8))
        assert Counter(i for e in graph for i in e) == {i: 3 for i in range(8)}
        good = {i for t in combinations(range(8), 3)
                if set(combinations(t, 2)) <= graph for i in t}
        aut = sum(all(edge_type(graph, p[i], p[j]) == 1 for i, j in graph)
                  for p in permutations(range(8)))
        assert len(good) == expected and aut == 16
        print("triangle roots", len(good), "automorphisms", aut)
    test_atoms(a, b)
    test_atoms(b, a)
    for m in (2, 4, 6, 8):
        n = 8 * m
        factor = factorial(n) // (16**m * factorial(m))
        delta = [(-1)**i * comb(m, i) * factor for i in range(m + 1)]
        for k in range(m):
            assert sum(d * comb(8 * i, k) for i, d in enumerate(delta)) == 0
        assert delta[m // 2] != 0
    print("ordered-root tests for both directions and four middle-coefficient tests passed")


def two_ball(n, graph, colours, root):
    inside = {root}
    for _ in range(2):
        inside |= {w for e in graph if inside.intersection(e) for w in e}
    labels = {v: (colours[v], sum(v in e for e in graph)) for v in inside}

    def encode(order):
        return (tuple(labels[v] for v in order),
                tuple(edge_type(graph, v, w) for v, w in combinations(order, 2)))

    return min(encode((root,) + p) for p in permutations(inside - {root}))


def test_colours():
    n = 4
    pairs = list(edges(n))
    all_laws, fixed = Counter(), Counter()
    for mask in range(1 << len(pairs)):
        graph = {e for i, e in enumerate(pairs) if (mask >> i) & 1}
        for colours in product((0, 1), repeat=n):
            law = tuple(sorted(two_ball(n, graph, colours, r) for r in range(n)))
            all_laws[law] += 1
            if colours == tuple(sorted(colours)):
                fixed[law] += 1
    assert set(all_laws) == set(fixed)
    for law, count in all_laws.items():
        ones = sum(ball[0][0][0] for ball in law)
        assert count == comb(n, ones) * fixed[law]
    print(sum(all_laws.values()), "coloured labelled objects,", len(fixed),
          "histograms, every fixed-colour factor correct")


if __name__ == "__main__":
    test_pieces()
    test_colours()
