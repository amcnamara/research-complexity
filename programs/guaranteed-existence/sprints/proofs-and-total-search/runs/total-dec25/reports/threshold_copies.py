"""Finite checks for ThresholdCopies. No search over certificates."""

from itertools import product
from math import comb


def check_charge(n):
    """All pairs of pointer functions on n vertices, including self pointers."""
    count = 0
    for out, pred in product(product(range(n), repeat=n), repeat=2):
        total = 0
        for v in range(n):
            missing_out = pred[out[v]] != v
            missing_in = out[pred[v]] != v
            plus = missing_out
            other = not missing_in if v == 0 else missing_in
            edges = {(a, b) for a, b in enumerate(out) if pred[b] == a}
            i, o = degree(edges, v)
            mandatory = o == 0 or (i == 1 if v == 0 else i == 0)
            assert (int(v == 0) + i - o) == plus + (other if v == 0 else -other)
            assert not (plus or other) or mandatory
            total += plus + (other if v == 0 else -other)
        assert total == 1
        count += 1
    return count


def paths(n):
    """Actual graphs for the upper bound. No loops, isolates or double pointers."""
    edges = [(i, j) for i in range(n) for j in range(1, n) if i != j]
    for flags in product([0, 1], repeat=len(edges)):
        graph = {(i, j) for (i, j), flag in zip(edges, flags) if flag}
        outs = {i for i, _ in graph}
        ins = {j for _, j in graph}
        if len(outs) == len(ins) == len(graph) and outs | ins == set(range(n)):
            yield graph


def degree(graph, v):
    return sum(y == v for _, y in graph), sum(x == v for x, _ in graph)


def glue(g, h, n):
    """Attach one h at each nonroot endpoint of g. Disabled copies cycle."""
    graph = {((i, 0), (j, 0)) for i, j in g}
    expected = {}
    for v in range(1, n):
        i, o = degree(g, v)
        if i == o:
            for j in range(1, n):
                graph.add(((v, j), (v, j % (n - 1) + 1)))
            continue
        for a, b in h:
            tail, head = (a, b) if i else (b, a)
            graph.add(((v, tail), (v, head)))
        for j in range(1, n):
            d = degree(h, j)
            if d[0] != d[1]:
                expected[v, j] = d if i else d[::-1]
    vertices = {(0, 0)} | set(product(range(1, n), range(n)))
    assert {v for edge in graph for v in edge} == vertices
    assert degree(graph, (0, 0)) == (0, 1)
    for v in vertices - {(0, 0)}:
        assert degree(graph, v) == expected.get(v, (1, 1))
    return len(expected)


def split(bits, target):
    if target == 0:
        return 1
    if not bits:
        return 0
    first, rest = bits[0], bits[1:]
    return first * split(rest, target - 1) + (1 - first) * split(rest, target)


def check_tree(d):
    cases = 0
    for s in range(d + 2):
        stops = set()
        for bits in product([0, 1], repeat=d):
            assert split(bits, s) == int(sum(bits) >= s)
            if sum(bits) >= s:
                stops.add(tuple(i for i, b in enumerate(bits) if b)[:s])
            cases += 1
        assert len(stops) == comb(d, s)
    return cases


def main():
    print("charge profiles", sum(check_charge(n) for n in range(1, 5)))
    graphs = list(paths(4))
    counts = [glue(g, h, 4) for g, h in product(graphs, repeat=2)]
    print("graph pairs", len(counts), "endpoint range", min(counts), max(counts))
    print("threshold cases", sum(check_tree(d) for d in range(10)))


if __name__ == "__main__":
    main()
