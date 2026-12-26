"""Check the winner restrictions term by term on the shared expansion."""
from collections import Counter
from itertools import combinations
from math import prod

from verify import shared


def projections(edges, outside, inside):
    """For each outside pivot return (pivot, coefficient, residual) if nonzero."""
    residual = frozenset((i, j) for i, j in edges if i in inside and j in inside)
    tests = edges - residual
    for i in outside:
        rest = [j for j in outside if j != i]
        fixed = set(combinations([i] + rest, 2))
        fixed.update((u, v) for u in inside for v in rest)
        low = fixed | {(u, i) for u in inside}
        high = fixed | {(i, u) for u in inside}
        sign = int(tests <= low) - int(tests <= high)
        if sign:
            yield i, sign, residual


def check(labels):
    if len(labels) < 6:
        return 1
    mid = len(labels) // 2
    outside, inside = labels[mid:], labels[:mid]
    child = Counter({edges: c for c, edges in shared(inside)})
    actual = {i: Counter() for i in outside}
    for c, edges in shared(labels):
        assert any(j == labels[0] for _, j in edges)
        surviving = list(projections(edges, outside, inside))
        assert len(surviving) <= 1
        for i, sign, residual in surviving:
            actual[i][residual] += c * sign
    for terms in actual.values():
        assert terms == child
    return len(outside) * check(inside)


def unrestricted(labels):
    """Cycle with leaves. It survives every pivot sequence."""
    chain = []
    while len(labels) >= 6:
        mid = len(labels) // 2
        chain.append((labels[mid:], labels[:mid]))
        labels = labels[:mid]
    u, v, w = labels[:3]
    edges = frozenset({(u, v), (v, w), (w, u)}) | {
        (u, i) for i in chain[0][0] + chain[0][1] if i not in (u, v, w)
    }
    for outside, inside in chain:
        choices = list(projections(edges, outside, inside))
        assert len(choices) == len(outside)
        edges = choices[0][2]
        assert all(sign == 1 and residual == edges for _, sign, residual in choices)
    return prod(len(outside) for outside, _ in chain)


if __name__ == "__main__":
    for n in range(6, 17):
        order = list(range(n))
        branches = check(order)
        assert unrestricted(order) == branches
        print(n, "pivot sequences", branches, "max shared term", 1,
              "unrestricted example", branches)
