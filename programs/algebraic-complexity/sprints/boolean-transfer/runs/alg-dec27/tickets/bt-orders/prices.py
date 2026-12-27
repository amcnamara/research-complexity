"""Finite controls for rotations, greedy skips, and conditional averaging."""
from collections import Counter
from itertools import combinations, permutations
from math import factorial
from random import Random


def edge(u, v):
    return min(u, v), max(u, v)


def greedy(n, times, graph):
    color = list(range(n))
    tree = set()
    for u, v in sorted(graph, key=times.get):
        a, b = color[u], color[v]
        if a != b:
            tree.add((u, v))
            color = [a if c == b else c for c in color]
    return tree, sorted(color.count(c) for c in set(color))


def rotations(n):
    m = n-3
    edges = list(combinations(range(n), 2))
    orders = [edges, edges[::-1], Random(717).sample(edges, len(edges))]
    total = 0
    for order in orders:
        times = {e: i for i, e in enumerate(order)}
        successes = Counter()
        for labels in permutations(range(n)):
            v, other = labels[:m], labels[m:]
            spokes = [edge(a, other[0]) for a in v]
            path = [edge(a, b) for a, b in zip(v, v[1:])]
            y = set(path) | set(combinations(sorted(other), 2))
            tree, sizes = greedy(n, times, y)
            assert set(path) <= tree and sizes == [3, m]
            for i, e in enumerate(path, 1):
                used = set()
                for j in range(1, min(i, m-i)+1):
                    pair = {spokes[i-j], spokes[i+j-1]}
                    assert len(pair) == 2 and not pair & used
                    used |= pair
                    cycle = pair | set(path[i-j:i+j-1])
                    assert len(cycle) == 2*j+1
                    new, parts = greedy(n, times, y | pair)
                    assert parts == [n]
                    last = max(cycle, key=times.get)
                    assert (e not in new) == (e == last)
                    successes[i, j] += int(e not in new)
                    total += 1
        for j in range(1, (m+1)//2):
            for i in range(j, m-j+1):
                assert successes[i, j] * (2*j+1) == factorial(n)
    print(f"K{n}: {total} two-spoke tests, exact rotation counts")


def masks():
    # At n=6 use all masks with exact product weights (p=1/16).
    # For each forest A sum weights on its supersets by subset recursion.
    n = 6
    edges = list(combinations(range(n), 2))
    N = len(edges)
    weights = [15**(N-i.bit_count()) for i in range(1 << N)]
    for i in range(N):
        for x in range(1 << N):
            if not x >> i & 1:
                weights[x] += weights[x | 1 << i]
    assert weights[0] == 16**N
    tested = 0
    times = {e: i for i, e in enumerate(edges)}
    for x in range(1 << N):
        if x.bit_count() >= n:
            continue
        graph = {e for i, e in enumerate(edges) if x >> i & 1}
        if greedy(n, times, graph)[0] != graph:
            continue
        assert weights[x] > 0
        for i, f in enumerate(edges):
            if f not in graph:
                assert 16*weights[x | 1 << i] == weights[x]
                tested += 1
    print(f"K{n}: {tested} forest and outside edge pairs, exact conditional weights")


if __name__ == "__main__":
    rotations(6)
    rotations(8)
    masks()
