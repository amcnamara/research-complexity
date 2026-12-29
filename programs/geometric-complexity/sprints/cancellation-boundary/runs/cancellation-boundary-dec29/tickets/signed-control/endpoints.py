"""Finite incidence and witness tests for the bipartite comparison only."""

from collections import Counter
from itertools import product

from control import fibers
from prices import common_graph, rank


def endpoints(m, k, width):
    # Keep the prefix of each branch, replacing the sink by tuple choices.
    j = k - width
    assert 0 <= j < k
    _, _, size, old = common_graph(m, j)
    edges = {(u, v): label for (u, v), label in old.items() if 1 not in (u, v)}
    tails = [max(pair) for pair in old if 1 in pair]
    assert len(tails) == 2
    labels = ["center"] + list(product(range(k), range(1, m)))
    restored = Counter()
    # A perfect matching with just one retained sink checks that choice.
    for index, word in enumerate(product(range(m), repeat=width)):
        terminal = 1 if index == 0 else size + index - 1
        vertex = tuple(labels.index((j + i, x)) for i, x in enumerate(word) if x)
        for x, tail in enumerate(tails):
            key = tuple(sorted((terminal, tail)))
            edges[key] = vertex + (0,) * (2 * x * word.count(0))
        trial = {
            key: label
            for key, label in edges.items()
            if 1 not in key and max(key) < size
        }
        for tail in tails:
            trial[1, tail] = edges[tuple(sorted((terminal, tail)))]
        restored.update(fibers((labels, [], size, trial)))
    assert restored == fibers(common_graph(m, k))
    order = size - 1 + m**width
    internal = 2 * (j + 1 + j * m)
    assert order == 2 * internal + 1 + m**width
    assert len(edges) == internal + 2 + 4 * j * m + 2 * m**width
    incidence = [[int(i in edge) for i in range(order)] for edge in edges]
    combined = [
        row + [int(p in label) for p in range(1, len(labels))]
        for row, label in zip(incidence, edges.values())
    ]
    residual = rank(combined) - rank(incidence)
    assert residual == j * (m - 1)
    print(f"{m=} {k=} {width=} {order=} records={restored.total()} {residual=}")


if __name__ == "__main__":
    for m, k in ((4, 2), (4, 3), (8, 2)):
        for width in range(1, k + 1):
            endpoints(m, k, width)
