"""Finite checks for CONTROL.md. Run with ordinary Python 3, no packages."""
from itertools import combinations
from math import comb, perm


def prism(m, expand):
    graph = {}

    def edge(x, y):
        assert x != y and y not in graph.get(x, set())
        graph.setdefault(x, set()).add(y)
        graph.setdefault(y, set()).add(x)

    def port(i, side):
        return (i, side if i < expand else 0)

    for i in range(m):
        if i < expand:
            for a, b in combinations(range(3), 2):
                edge(port(i, a), port(i, b))
        edge(port(i, 1), port((i + 1) % m, 0))
        edge(port(i, 2), port(i + m, 0))
        edge(port(i + m, 0), port((i + 1) % m + m, 0))
    return graph


def marked(g, root):
    reach = {root}
    for _ in range(3):
        reach = {y for x in reach for y in g[x]}
    return root in reach


def check(g, n, good):
    assert len(g) == n and all(len(v) == 3 for v in g.values())
    assert sum(marked(g, x) for x in g) == good
    for k in range(3):
        for lost in combinations(g, k):
            remaining = set(g).difference(lost)
            todo = [remaining.pop()]
            while todo:
                fresh = g[todo.pop()] & remaining
                remaining.difference_update(fresh)
                todo.extend(fresh)
            assert not remaining


if __name__ == "__main__":
    for r in range(2, 13):
        check(prism(2*r, r), 6*r, 3*r)
        check(prism(3*r, 0), 6*r, 0)
    print("22 graphs passed size, cubicity, marked walk and vertex deletion tests.")
    for m in range(2, 25, 2):
        weights = [(-1)**i * comb(m, i) for i in range(m+1)]
        for k in range(m+1):
            diff = sum(w * perm(6*i, k) for i, w in enumerate(weights))
            assert (diff == 0) == (k < m)
        assert weights[m//2] != 0
    print("12 parity pairs passed all moment checks through the first difference.")
