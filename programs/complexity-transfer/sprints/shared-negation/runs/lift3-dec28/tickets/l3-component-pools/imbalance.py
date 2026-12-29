"""Test the two distributions, isolated vertices and exact pad counts.
The tap check uses the same finite matching rounds as taps.py.
"""
from itertools import product, permutations
from taps import check


def gaps(n, w, m, edges):
    blocks = [{j} for j in range(2*n)]
    for u, v in edges:
        S = blocks[u] | blocks[v+n]
        for x in S:
            blocks[x] = S
    pairs = [(sum(i < n for i in B), sum(i >= n for i in B))
             for j, B in enumerate(blocks) if min(B) == j]
    total = sum(min(((2*w-6)*m*a + 6*m*b)//w, 2*m*b) for a, b in pairs)
    gap = sum(max(0, b-a) for a, b in pairs)
    assert w*total + (2*w-6)*m*gap <= 2*w*m*n
    assert (gap == 0) == (total == 2*m*n)
    return gap, total


if __name__ == "__main__":
    # check() includes the two path ends in the node count.
    for m in [4, 7, 30, 90]:
        s, c, _ = check(4*m-2, {3*i-1: 1 for i in range(1, m+1)}, 0, lambda a: 0)
        assert (s, c) == (6*m, 2*m)
    span = odd = biased = matching = 0
    for n, w in product(range(1, 8), (4, 8, 16, 64)):
        m = n**4
        for p in permutations(range(n)):
            assert gaps(n, w, m, enumerate(p)) == (0, 2*m*n)
            matching += 1
        for colors in product(range(2), repeat=2*n):
            edges = ((i, j) for i in range(n) for j in range(n) if colors[i] == colors[n+j])
            gap, total = gaps(n, w, m, edges)
            span += 1
            if sum(colors) % 2:
                assert gap > 0 and 2*total <= 4*m*n-m
                odd += 1
            if w*(sum(colors[:n])+n-sum(colors[n:])) <= 4*n:
                assert gap*w >= n*(w-4)
                assert total*w <= 14*m*n
                biased += 1
    print("matchings, colorings, odd, low minority", matching, span, odd, biased)
