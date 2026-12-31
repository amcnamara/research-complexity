"""Replay the ordered triple covering and the cost of adding its witnesses."""
from itertools import combinations, product
from fractions import Fraction


def cover(active, edges):
    rest = set(active)
    witnesses = []
    while rest:
        j = max(rest)
        witnesses.append(j)
        rest = {i for i in rest if i < j and (i, j) not in edges}
    assert len(witnesses) <= 2
    for i in set(active) - set(witnesses):
        assert any((i, j) in edges for j in witnesses)
    return witnesses


def check():
    count = 0
    vertices = range(6)
    pairs = tuple(combinations(vertices, 2))
    triples = [set(combinations(t, 2)) for t in combinations(vertices, 3)]
    for r in range(len(pairs)+1):
        for edge_tuple in combinations(pairs, r):
            edges = set(edge_tuple)
            if all(t & edges for t in triples):
                cover(vertices, edges)
                count += 1
    budgets = 0
    # Two interleaved stages. Every edge except those crossing the two parity classes.
    edges = {(i, j) for i, j in pairs if i % 2 == j % 2}
    for sizes in product(range(4), repeat=6):
        for cap in (1, 2, 3):
            E = sum(sizes)
            w = Fraction(E, 4*cap)
            retained = {i for i in vertices if sizes[i] <= w}
            labels = [j for h in (0, 1)
                      for j in cover(retained & set(range(3*h, 3*h+3)), edges)]
            assert 6-len(retained) <= 4*cap
            assert cap*sum(sizes[i] for i in labels) <= E
            budgets += 1
    return count, budgets


if __name__ == "__main__":
    print("triple covers and budgets", check())
