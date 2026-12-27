"""Exhaust sparse incidence assignments and the first extra-entry test over F2."""
from itertools import product
from math import prod


def check(edges, q):
    vertices = sorted({v for e in edges for v in e})
    incident = {v: [i for i, e in enumerate(edges) if v in e] for v in vertices}
    slots = [(v, i) for v in vertices for i in incident[v]]
    tuples = {v: list(product(range(q), repeat=len(incident[v]))) for v in vertices}
    alpha = {(v, i, a): a[incident[v].index(i)] for v, i in slots for a in tuples[v]}

    def term(labels):
        return frozenset((v, i, tuple(labels[e] for e in incident[v])) for v, i in slots)

    target = {term(z) for z in product(range(q), repeat=len(edges))}
    assert len(target) == q**len(edges)

    def values(on):
        a = prod(sum(all((v, i, x) in on for i in incident[v])
                     for x in tuples[v]) for v in vertices)
        b = prod(sum(sum((u, i, x) in on for x in tuples[u] if alpha[u, i, x] == j)
                     * sum((v, i, x) in on for x in tuples[v] if alpha[v, i, x] == j)
                     for j in range(q)) for i, (u, v) in enumerate(edges))
        return (a*b) % 2, sum(z <= on for z in target) % 2

    count = 0
    for selected in product(*[[None] + tuples[v] for v, _ in slots]):
        on = {(v, i, x) for (v, i), x in zip(slots, selected) if x is not None}
        left, right = values(on)
        assert left == right
        count += 1

    # All-zero edge labels. Turn on a second entry of just one incidence.
    base = term([0]*len(edges))
    v, i = slots[0]
    extra = list(tuples[v][0])
    extra[-1] = 1  # if degree>1 this preserves the current edge label
    assert values(base | {(v, i, tuple(extra))}) == (0, 1)
    return count, len(target)


if __name__ == "__main__":
    for graph, q in (([(0, 1)], 2), ([(0, 1), (0, 2)], 3),
                     ([(0, 1), (0, 1)], 2), ([(0, 1), (1, 2), (2, 0)], 2)):
        print(graph, q, check(graph, q))
