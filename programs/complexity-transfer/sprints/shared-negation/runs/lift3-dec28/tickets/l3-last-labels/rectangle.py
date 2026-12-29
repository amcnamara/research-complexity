"""Deterministic finite controls for the common square argument."""

from itertools import combinations, product
from math import comb
from random import Random


def winner(sequence, row, col):
    return next((i for i, (f, g) in enumerate(sequence) if f[row] >= g[col]), -1)


def box(sequence, rows, cols):
    m = len(sequence)
    u, v = (len(rows)+m)//(m+1), (len(cols)+m)//(m+1)
    for i, (f, g) in enumerate(sequence):
        X = sorted(rows, key=f.__getitem__, reverse=True)
        Y = sorted(cols, key=g.__getitem__)
        if f[X[u-1]] >= g[Y[v-1]]:
            rows, cols, index = X[:u], Y[:v], i
            break
        rows, cols = X[u-1:], Y[v-1:]
    else:
        index = -1
    assert len(rows) >= u and len(cols) >= v
    assert all(winner(sequence, x, y) == index for x in rows for y in cols)
    return rows, cols, index


def test_boxes():
    vec = list(product(range(2), repeat=3))
    sequences = 0
    for seq in product(product(vec, repeat=2), repeat=2):
        box(seq, range(3), range(3))
        sequences += 1
    rng = Random(1067)
    for _ in range(1500):
        rows, cols = list(range(41)), list(range(37))
        den = 1
        for stage in range(3):
            m = 1 + rng.randrange(4)
            seq = [([rng.randrange(9) for _ in range(41)],
                    [rng.randrange(9) for _ in range(37)]) for _ in range(m)]
            rows, cols, i = box(seq, rows, cols)
            den *= m+1
            assert den*len(rows) >= 41 and den*len(cols) >= 37
            rng.seed((i+2)*1000000 + stage + rng.randrange(100000))
    print(sequences, "ordered lists with ties and 1500 adaptive triples")


def cover(edges, vertices):
    pairs = []
    used = set()
    for x, y in edges:
        if x in vertices and y in vertices and x not in used and y not in used:
            used.update((x, y))
            pairs.append((x, y))
    assert len(used) == 2*len(pairs)
    assert all(x in used or y in used for x, y in edges
               if x in vertices and y in vertices)
    return used


def sample():
    # Four independent pools, representing two clusters with both orientations.
    k = 3
    edges = list(combinations(range(4*k), 2))
    outcomes = [set(i*k+w for i, w in enumerate(draw))
                for draw in product(range(k), repeat=4)]
    n = 0
    for e, f in combinations(edges, 2):
        if not set(e).isdisjoint(f):
            continue
        assert sum(set(e+f) <= s for s in outcomes)*k**4 <= len(outcomes)
        n += 1
    rng = Random(4407)
    for _ in range(300):
        menus = [rng.sample(edges, rng.randrange(2, 6)) for _ in range(3)]
        for graph in menus:
            large = sum(len(cover(graph, s)) >= 4 for s in outcomes)
            assert large*k**4 <= len(outcomes)*comb(len(graph), 2)
        assert any(all(len(cover(g, s)) < 4 for g in menus) for s in outcomes)
    print(n, "specified matchings and 300 three-graph menus")


def expansion():
    # Distinct covers per alternative. Substitution exposes one-sided terms.
    rng = Random(9438)
    assignments = list(product(range(2), repeat=6))
    universe = set(range(6))
    for _ in range(100):
        interactions = rng.sample(list(combinations(range(6), 2)), 5)
        c = sorted(cover(interactions, universe))
        costs = [rng.randrange(-4, 5) for _ in interactions]
        level = rng.randrange(-3, 4)

        def total(z):
            return sum(w*z[i]*z[j] for w, (i, j) in zip(costs, interactions))

        for z in assignments:
            fixed = {i: z[i] for i in c}
            left = tuple(fixed.get(i, z[i] if i % 2 == 0 else 0) for i in range(6))
            right = tuple(fixed.get(i, z[i] if i % 2 else 0) for i in range(6))
            base = tuple(fixed.get(i, 0) for i in range(6))
            assert (total(z) >= level) == (
                total(left) >= level + total(base) - total(right))
    print("6400 substitutions across 100 distinct cover trials")


if __name__ == "__main__":
    test_boxes()
    sample()
    expansion()
