"""Finite checks on matching controls, masks and marginal encodings only."""

from collections import Counter
from itertools import product
from math import gcd

from control import build, fibers


def leaves(m, n, complete):
    """Undo ordinary folding by private leaves, with optional parity completion."""
    coords, gates, total, original = build(m, n, folded=True)
    size = total - 2 * (m + n)  # Remove just the old parity chain.
    edges = {e: label for e, label in original.items() if max(e) < size}
    outlets = list(range(n, 2 * n + m))
    for j, options in enumerate(gates):
        assert edges.pop((j, n + j)) == (len(coords) + j,)
        edges[j, n + j] = (options[0],)
        for i in options[1:]:
            edges[j, size] = (i,)
            outlets.append(size)
            size += 1
    if complete:
        for j, d in enumerate(outlets):
            edges[d, size] = ()
            edges[d, size + 1] = ()
            edges[size, size + 1] = ()
            if j:
                edges[size - 1, size] = ()
            size += 2
    else:
        for d in outlets[:n] + outlets[n + m :]:
            assert sum(d in e for e in edges) == 1
    return coords, [], size, edges


def rank(rows):
    """Fraction-free elimination with primitive integer rows."""
    pivots = {}
    for w in rows:
        for i, basis in pivots.items():
            if w[i]:
                w = [basis[i] * x - w[i] * y for x, y in zip(w, basis)]
                scale = gcd(*w) or 1
                w = [x // scale for x in w]
        if any(w):
            pivots[next(i for i, x in enumerate(w) if x)] = w
    return len(pivots)


def residual(graph, m):
    coords, _, order, edges = graph
    prices = [
        coords.index(("y", 2 * m + i, j)) for i in range(m) for j in range(m) if i != j
    ]
    incidence = [[int(v in edge) for v in range(order)] for edge in edges]
    combined = [
        row + [label.count(p) for p in prices]
        for row, label in zip(incidence, edges.values())
    ]
    return rank(combined) - rank(incidence)


def comparison():
    assert fibers(leaves(2, 6, True)) == fibers(build(2, 6))
    for m, n in ((2, 6), (4, 18)):
        got = [
            residual(graph, m)
            for graph in (leaves(m, n, False), leaves(m, n, True), build(m, n))
        ]
        assert got == [0, m * (m - 1), m * (m - 1)]
        print(f"{m=} leaf, completed leaf and full ranks {got}")


def common_graph(m, k):
    """A cheap bipartite summand on the two-port score space, one block."""
    labels = ["center"] + list(product(range(k), range(1, m)))
    edge = {}
    size = 2  # source out, sink in

    def pair():
        nonlocal size
        a, b = size, size + 1
        size += 2
        edge[a, b] = ()
        return a, b

    def arc(a, b, terms=()):
        key = min(a, b), max(a, b)
        assert (a % 2, b % 2) == (0, 1) and key not in edge
        edge[key] = terms

    for x in (0, 1):
        tail, start = pair()
        arc(0, start, (0,) if x == 0 else ())
        for i in range(k):
            head, end = pair()
            for j in range(m):
                out, enter = pair()
                arc(tail, enter, (labels.index((i, j)),) if j else ((0,) if x else ()))
                arc(out, end, (0,) if x and j == 0 else ())
            tail = head
        arc(tail, 1)
    assert size == 2 + 4 * (k + 1 + k * m)
    assert len(edge) == 2 * (k + 1 + k * m) + 4 + 4 * k * m
    return labels, [], size, edge


def summand(m, k):
    graph = common_graph(m, k)
    expected = Counter()
    for x in (0, 1):
        for choices in product(range(m), repeat=k):
            charge = (1 - x) + 2 * x * choices.count(0)
            flags = tuple(int(j == c) for c in choices for j in range(1, m))
            expected[(charge, *flags)] += 1
    counts = fibers(graph)
    assert counts == expected
    print(f"Summand {m=} {k=} {counts.total()} perfect matchings")
    return counts


def masks(m, k, counts):
    allowed = []
    for pair_bits in product(range(2), repeat=k):
        if all(pair_bits[i - 1] == pair_bits[i] for i in range(k)):
            allowed.append(tuple(1 - p for p in pair_bits))
    assert set(allowed) == {(0,) * k, (1,) * k}
    valid = 0
    for mask in product(range(m), repeat=k):
        s = sum(c != 0 for c in mask)
        if not s:
            continue
        valid += 1
        # Multiply all prices by s. Positive masks use the chosen alternate,
        # omitted positions keep label 1 in both endpoint configurations.
        p = tuple(
            (2 * s - 1 if c else 3 * s) if j == (c or 1) else -s
            for c in mask
            for j in range(1, m)
        )
        direction = tuple(int(j == c) for c in mask for j in range(1, m))
        floor = max(sum(a * b for a, b in zip(row, (s, *p))) for row in counts)
        top = [
            row for row in counts if sum(a * b for a, b in zip(row, (s, *p))) == floor
        ]
        assert len(top) == 2
        low, high = sorted(top)
        assert tuple(a - b for a, b in zip(low[1:], high[1:])) == direction
        assert low[0] == 1 and high[0] == 2 * s
        assert sum(counts[row] for row in top) == 2
    assert valid == m**k - 1
    print(f"{valid} distinct mask lines with two tied summand paths")


if __name__ == "__main__":
    comparison()
    for m, k in ((4, 2), (4, 3), (8, 2)):
        masks(m, k, summand(m, k))
