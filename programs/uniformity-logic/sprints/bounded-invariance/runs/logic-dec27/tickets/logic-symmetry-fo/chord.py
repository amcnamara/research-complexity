"""Finite checks of the five-edge argument for FO with two variable names.

A path goes from 0 to 1 to ... to n-1. Values of order[i] are ranks.
The colors are arbitrary. This exercises a selection lemma, with no
formulas or satisfiability queries as inputs.
"""

from itertools import permutations, combinations


def check(order, colors, edges):
    def diagram(u, v, extra=None):
        return (colors[u], colors[v], u == v, order[u] < order[v],
                u+1 == v or extra == (u, v), v+1 == u or extra == (v, u))

    def adjacent(u, v):
        return abs(u-v) <= 1

    assert len(edges) == 5 and len({diagram(i, i+1) for i in edges}) == 1
    sign = 1 if order[edges[0]] < order[edges[0]+1] else -1
    a = min(edges, key=lambda i: sign*order[i])
    possible = [i+1 for i in edges if not adjacent(a, i+1)]
    assert len(possible) >= 3
    b = max(possible, key=lambda j: sign*order[j])
    assert any(not adjacent(j-1, b) for j in possible)
    for u in (a, b):
        before = {diagram(u, v) for v in range(len(order))}
        after = {diagram(u, v, (a, b)) for v in range(len(order))}
        assert before == after


def run():
    orientations = 0
    # All 5-edge subsets of a 7-edge path with the same orientation.
    # With a single color, every such subset qualifies.
    for order in permutations(range(8)):
        for direction in (True, False):
            part = [i for i in range(7) if (order[i] < order[i+1]) == direction]
            for group in combinations(part, 5):
                check(order, [0]*8, group)
                orientations += 1
    # Distinct source and target colors, including interleaved endpoints.
    distinct = 0
    for order in permutations(range(10)):
        forward = order[0] < order[1]
        if all((order[i] < order[i+1]) == forward for i in (2, 4, 6, 8)):
            check(order, [0, 1]*5, tuple(range(0, 10, 2)))
            distinct += 1
    assert distinct == 226800
    print(f"{orientations} single-color and {distinct} two-color groups checked")


if __name__ == "__main__":
    run()
