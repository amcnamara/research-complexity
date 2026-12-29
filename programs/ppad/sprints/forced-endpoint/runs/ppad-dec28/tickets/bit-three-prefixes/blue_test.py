"""Permutations of a fixed synthetic blue print with essential names."""
from itertools import permutations
from math import factorial
from print_test import constant, edges, encode, wire


def act(row, perm):
    moved = []
    for f in row:
        g = [None] * len(f)
        for i, (k, a, b) in enumerate(f, 1):
            g[perm[i] - 1] = (perm[k], a, b)
        moved.append(g)
    return moved


def check(m):
    S = [constant(0), constant(1), wire(3)] + [wire(i) for i in range(3, m)]
    P = [constant(0), constant(0), wire(3)] + [constant(0)] * (m - 3)
    graph = edges((S, P))
    assert len(graph) == 2
    assert len(set().union(*graph)) == 4
    assert all(x[0] == 0 for edge in graph for x in edge)
    orbit = set()
    for tail in permutations(range(2, m + 1)):
        perm = (0, 1) + tail
        orbit.add(encode(act((S, P), perm), m))
    assert len(orbit) == factorial(m - 1)
    return len(orbit)


if __name__ == "__main__":
    assert __debug__
    print("orbit sizes", [check(m) for m in range(3, 9)])
