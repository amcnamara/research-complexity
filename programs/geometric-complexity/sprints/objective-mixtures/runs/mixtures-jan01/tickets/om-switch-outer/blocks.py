"""Exact identities for the known-zero family in blocks.md."""
from fractions import Fraction
from itertools import combinations
from math import comb


def loss(t):
    return 1 - t + comb(t, 2)


def subsets(xs):
    return [frozenset(t) for n in range(len(xs) + 1) for t in combinations(xs, n)]


def triple():
    rows = range(8)
    rects = [({0, 7}, {0, 7})]
    for i in range(3):
        x, y, z = [1 << ((i + j) % 3) for j in range(3)]
        rects += [({y+z, y}, {0, x}), ({0, z}, {x, x+y})]
    matrix = [[sum((a in left) * (v in right) for left, right in rects)
               for v in rows] for a in rows]
    assert all(matrix[a][v] == loss((a & v).bit_count()) for a in rows for v in rows)
    return matrix


def table():
    block = triple()

    def value(a, v, length):
        if length < 3:
            return loss((a & v).bit_count())
        aa, vv = a >> 3, v >> 3
        t = block[a % 8][v % 8]
        j = (a & v & 7).bit_count()
        s = (aa & vv).bit_count()
        return (t * value(aa, vv, length-3) + (1-t)*comb(s, 2) + comb(j, 2)*s)

    entries = 0
    for m in range(10):
        for a in range(1 << m):
            for v in range(1 << m):
                y = value(a, v, m)
                assert y == loss((a & v).bit_count())
                entries += 1
    return entries


def masks():
    # Expand by the six variable positions, in an order different from the mask.
    labels = list(range(9))
    free = [7, 1, 4, 6, 0, 3]
    fixed = [2, 5, 8]
    sets = subsets(list(range(6)))
    entries = 0
    for a0 in combinations(labels, 3):
        a = set(a0)
        y = {(i, j): int(i in a and j in a) for i, j in combinations(labels, 2)}
        pair = lambda i, j: y[min(i, j), max(i, j)]
        mass = Fraction(sum(y.values()), 3)
        p = [Fraction(sum(pair(i, j) for j in labels if i != j), 2) for i in labels]
        for u in subsets(fixed):
            const = mass - sum(p[i] for i in u) + sum(pair(i, j) for i, j in combinations(u, 2))
            lin = [-p[t] + sum(pair(i, t) for i in u) for t in free]
            quad = {(i, j): pair(free[i], free[j]) for i, j in combinations(range(6), 2)}
            q = len(u & a)
            for w in sets:
                b = {free[t] for t in w}
                s = len(a & b)
                z = loss(s) if q == 0 else loss(q) + (q-1)*s + comb(s, 2)
                lhs = (const + sum(lin[t] for t in w)
                       + sum(quad[i, j] for i, j in combinations(sorted(w), 2)))
                assert z == loss(len((u | b) & a)) == lhs
                entries += 1
    return entries


def overlaps():
    # The two distinct unions could have the same six-element crossing.
    a, b = {0, 1, 2, 3}, {0, 1, 2, 4}
    for x in ({5, 6, 7}, {5, 6, 8}):
        union = a | b | x
        partner = union - b
        assert a | (union - a) == partner | b == union
        assert len(a ^ partner) == 6
        assert all(len(r & c) in (0, 3) for r in (a, partner) for c in (union-a, b))
    assert loss(len(a & b)) == 1


def sizes():
    for n in range(1, 2049):
        b = sum(comb(n, j) for j in range(n//8 + 1))
        assert b**16 <= 2**(9*n)
    assert 2**27 < 7**12  # 27/16 < 2 log2(7) / 3


if __name__ == "__main__":
    print("subset entries", table(), "direct slots", masks())
    overlaps()
    sizes()
    print("overlap and 2048 size bounds passed")
