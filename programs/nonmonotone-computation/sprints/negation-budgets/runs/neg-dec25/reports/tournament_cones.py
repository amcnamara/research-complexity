"""Small checks for the 08:35 receiving argument. No asymptotic premise is tested."""

from itertools import combinations, permutations
from math import comb


def check_domains():
    n = 5
    vertices = range(n)
    pairs = list(combinations(vertices, 2))
    triples = list(combinations(vertices, 3))
    labels = [(a, b, c) for a, b, c in triples] + [(a, c, b) for a, b, c in triples]
    tested = overlap = 0
    for word in range(1 << len(pairs)):
        wins = {(j, i) if word >> k & 1 else (i, j) for k, (i, j) in enumerate(pairs)}
        stars = {i for i in vertices if all(i == j or (i, j) in wins for j in vertices)}
        cycles = {(a, b, c) for a, b, c in labels
                  if {(a, b), (b, c), (c, a)} <= wins}
        assert stars or cycles
        overlap += int(bool(stars and cycles))
        for group in triples:
            outside = set(vertices).difference(group)
            if not all((i, j) in wins for i in group for j in outside):
                continue
            assert stars.issubset(group)
            assert all(set(label) == set(group) for label in cycles)
            for a, b, c in permutations(group):
                assert ((a, b) in wins) == (int(a > b) == (word >> pairs.index(tuple(sorted((a, b)))) & 1))
            tested += 1
    assert tested == comb(5, 3) * (1 << 4)
    assert overlap > 0
    return tested, overlap


def check_counts():
    # All simple 3-uniform hypergraphs on six vertices. For m = 4,5 and
    # every m < r <= 6, test the lower bound on the number of heavy triples.
    n = 6
    triples = list(combinations(range(n), 3))
    count = []
    for m in (4, 5):
        masks = [sum(1 << i for i, edge in enumerate(triples) if set(edge) <= set(block))
                 for block in combinations(range(n), m)]
        tested = 0
        for graph in range(1 << len(triples)):
            if all(graph & mask for mask in masks):
                tested += 1
                for r in range(m + 1, n + 1):
                    assert graph.bit_count() * comb(r, 3) >= (r - m + 1) * comb(n, 3)
        assert tested > 0
        count.append(tested)
    return count


if __name__ == "__main__":
    print("restrictions and overlap controls", check_domains())
    print("covered hypergraphs", check_counts())
