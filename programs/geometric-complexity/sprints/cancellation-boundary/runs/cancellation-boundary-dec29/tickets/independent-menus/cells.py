"""Exact checks for graph-dependent equal-volume coupling and block traces."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import floor


def nearest(x):
    return floor(x + F(1, 2))


def axis(x, y):
    return nearest(x), nearest(y)


def tilted(x, y):
    # First round x+y; then take the nearest grid center on that line.
    s = nearest(x+y)
    a = nearest((s+x-y)/2)
    return a, s-a


def coupling(q):
    # Two-by-two torus. Even grid centers go to the axis procedure.
    # Odd grid centers go to the procedure asking for the sum.
    counts = Counter()
    assigned = Counter()
    for i, j in product(range(2*q), repeat=2):
        x, y = F(i, q), F(j, q)
        active = 0
        for b, proc in enumerate((axis, tilted)):
            u, v = proc(x, y)
            assert abs(u-x) <= 1 and abs(v-y) <= 1
            if (u+v) % 2 == b:
                active += 1
                assigned[u % 2, v % 2] += 1
        counts[active] += 1
    assert set(assigned.values()) == {q*q} and len(assigned) == 4
    assert counts[0] == counts[2] > 0
    assert sum(k*v for k, v in counts.items()) == 4*q*q
    return dict(counts)


def dot(x, y):
    return sum(i*j for i, j in zip(x, y, strict=True))


def orthogonal(rows):
    out = []
    for r in rows:
        v = r
        for u in out:
            scale = F(dot(v, u), dot(u, u))
            v = tuple(x-scale*y for x, y in zip(v, u))
        if any(v):
            out.append(v)
    return out


def block_trace(rows, b):
    return sum(F(dot(v[2*b:2*b+2], v[2*b:2*b+2]), dot(v, v))
               for v in orthogonal(rows))


def trace_tests():
    count = strict = 0
    for x, y in product(product((-1, 0, 1), repeat=4), repeat=2):
        normals = [(1, 0, 0, 0), (0, 0, 1, 0)]
        all_rows = normals+[x, y]
        total = sum(block_trace(all_rows, b) for b in (0, 1))
        assert total == len(orthogonal(all_rows))
        for b in (0, 1):
            other = normals[1-b]
            # Project off the revealed normal and stop at the first query.
            projected = tuple(v-dot(x, other)*z for v, z in zip(x, other))
            prefix = block_trace([projected], b)
            full = block_trace(all_rows, b)
            assert prefix <= full
            strict += prefix < full
            count += 1
    return count, strict


if __name__ == "__main__":
    print("assigned copies per input at refinement 16, 32, 64",
          [coupling(q) for q in (16, 32, 64)])
    print("trace bounds and strict inequalities", trace_tests())
