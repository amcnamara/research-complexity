"""Structural checks for the projection comparison. Python 3.13 and NumPy."""
from itertools import product
from math import sqrt
from collections import Counter

import numpy as np


def frame():
    omega = (-1 + 1j*sqrt(3))/2
    u = np.array([[1, 0]] + [[1/sqrt(3), sqrt(2/3)*omega**k] for k in range(3)])
    words = [0, 1, 2, 3, 3, 2, 1, 0]
    v = u[words].conj()/2
    np.testing.assert_allclose(v.conj().T @ v, np.eye(2), atol=1e-14)
    assert np.allclose((abs(v)**2).sum(axis=1)/2, 1/8)
    for i in range(3):
        matrix = np.moveaxis(v.reshape(2, 2, 2, 2), i, 2).reshape(4, 4)
        assert abs(abs(np.linalg.det(matrix)) - 1/12) < 1e-13

    effects = [np.outer(row.conj(), row) for row in v]
    dual = [12*e - np.eye(2) for e in effects]
    pauli = np.array([np.eye(2), [[0, 1], [1, 0]],
                      [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    for a in pauli:
        assert np.allclose(sum(np.trace(a @ e)*d for e, d in zip(effects, dual)), a)
    coefficients = np.array([[np.trace(a @ d).real for a in pauli] for d in dual])
    assert np.allclose(coefficients.T @ coefficients/8, np.diag([1, 3, 3, 3]))
    return v


def rank_tests(v):
    # Arbitrary physical splits, including those that scatter both triples.
    count = 0
    for g in (np.diag([1, 0]), np.ones((2, 2)), np.eye(2), np.array([[1, 1j], [-2, 1]])):
        f = (v @ g @ v.T).reshape((2,)*6)
        for sides in product(range(2), repeat=6):
            perm = sorted(range(6), key=lambda k: sides[k])
            matrix = f.transpose(perm).reshape(2**sides.count(0), -1)
            counts = [sum(sides[:3]), sum(sides[3:])]
            cross = sum(0 < a < 3 for a in counts)
            logical = np.linalg.matrix_rank(g) if (counts[0] >= 2) != (counts[1] >= 2) else 1
            assert np.linalg.matrix_rank(matrix, tol=1e-10) == 2**cross * logical
            count += 1
    print("physical cut ranks", count)


def shapes(n):
    # All unrooted binary trees on n labelled leaves. Negative names are internal.
    if n == 3:
        yield ((0, -1), (1, -1), (2, -1))
        return
    for edges in shapes(n-1):
        internal = 2-n
        for i, (a, b) in enumerate(edges):
            yield (edges[:i] + edges[i+1:] +
                   ((a, internal), (b, internal), (n-1, internal)))


def tree_tests():
    hist = Counter()
    # Nine labels grouped into three triples. Root at a subdivision of one edge.
    for edges in shapes(9):
        root = -8
        (x, y), *tail = edges
        adj = {i: [] for i in range(root, 9)}
        for a, b in tail + [(x, root), (y, root)]:
            adj[a].append(b)
            adj[b].append(a)
        order = [root]
        for v in order:
            for w in adj[v]:
                adj[w].remove(v)
                order.append(w)
        stats = {}
        for v in reversed(order):
            blocks = [stats[w] for w in adj[v]]
            if not blocks:
                tally = tuple(int(v//3 == j) for j in range(3))
            else:
                tally = tuple(a+b for a, b in zip(blocks[0][0], blocks[1][0]))
            cross = sum(i in (1, 2) for i in tally)
            major = sum(i >= 2 for i in tally)
            new = major - sum(t[1] for t in blocks)
            if blocks:
                assert all(new <= t[2] for t in blocks)
            stats[v] = (tally, major, cross, new)
        highest = max(t[2] for t in stats.values())
        hist[highest] += 1
        assert sum(t[3] for t in stats.values()) == 3
        for b in range(highest, 4):
            left = {}
            sizes = []
            for v in reversed(order):
                _, _, cross, new = stats[v]
                s = new + sum(left[w] for w in adj[v])
                cap = b - cross if v != root else 0
                if s > cap:
                    assert 1 <= s <= 2*b and 2**cap <= 2**(s-1)
                    sizes.append(s)
                    s = 0
                left[v] = s
            assert sum(sizes) == 3
    assert sum(hist.values()) == 135135
    print("nine-leaf trees by maximum number of split triples", sorted(hist.items()))


if __name__ == "__main__":
    rank_tests(frame())
    tree_tests()
