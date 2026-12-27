"""Check the radius-one comparison, independent of the radius-two theorem."""

from collections import Counter
from itertools import combinations

from examples import graph


def observations(g):
    return Counter(
        (len(neighbours), sum(u in g[v] for u, v in combinations(neighbours, 2)))
        for neighbours in g
    )


def check_vertices():
    # Every simplex vertex that survives, then the two cut-edge midpoints.
    pure = {
        (0, 0): graph(1, []),
        (1, 0): graph(2, [(0, 1)]),
        (2, 0): graph(4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        (2, 1): graph(3, combinations(range(3), 2)),
        (3, 0): graph(6, ((i, j) for i in range(3) for j in range(3, 6))),
        (3, 1): graph(6, [*combinations(range(3), 2), *combinations(range(3, 6), 2),
                          (0, 3), (1, 4), (2, 5)]),
        (3, 3): graph(4, combinations(range(4), 2)),
    }
    for key, g in pure.items():
        assert observations(g) == {key: len(g)}
    diamond = [e for e in combinations(range(4), 2) if e != (2, 3)]
    pair = diamond + [(i + 4, j + 4) for i, j in diamond] + [(2, 6), (3, 7)]
    assert observations(graph(4, diamond)) == {(3, 2): 2, (2, 1): 2}
    assert observations(graph(8, pair)) == {(3, 2): 4, (3, 1): 4}
    print("Seven pure laws and both equal mixtures realized.")


def check_up_to(n):
    for k in range(1, n + 1):
        edges = list(combinations(range(k), 2))
        tested = 0
        for mask in range(1 << len(edges)):
            subset = [e for i, e in enumerate(edges) if mask >> i & 1]
            if any(d > 3 for d in Counter(x for e in subset for x in e).values()):
                continue
            counts = observations(graph(k, subset))
            assert counts[3, 2] <= counts[2, 1] + counts[3, 1]
            tested += 1
        print("order", k, "labelled subcubic graphs", tested)


if __name__ == "__main__":
    check_vertices()
    check_up_to(6)
