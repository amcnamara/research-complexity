"""Finite test of the overlapping-vertex deduction in the hour-one report.

Run with python3 -B intersections.py. Two edge-disjoint paths share every
vertex of K4. This tests the port restriction, not the asymptotic estimate.
The adverse count tests the specific table witness with offsets omitted.
It says nothing about the existence of some other containing column.
"""

from collections import Counter
from itertools import product


def words(n):
    return list(product((0, 1), repeat=n))


vertices = range(4)
paths = [[(0, 1), (1, 2), (2, 3)], [(2, 0), (0, 3), (3, 1)]]
edges = paths[0] + paths[1]
assert len({tuple(sorted(e)) for e in edges}) == 6
stars = [[i for i, e in enumerate(edges) if v in e] for v in vertices]
ports = [(v, t) for v in vertices for t in words(3)]
parts = [[[i for i in star if i // 3 == k] for star in stars] for k in range(2)]


def section(v, t, k):
    return v, tuple(a for a, i in zip(t, stars[v]) if i // 3 == k)


def local_row(k, a):
    return {(v, tuple(a[i % 3] for i in parts[k][v])) for v in vertices}


def project(left, right):
    return {(v, t) for v, t in ports
            if section(v, t, 0) in left and section(v, t, 1) in right}


def column(tables, charge):
    return {(v, t) for v, t in ports
            if sum(tables[2*i + a] for i, a in zip(stars[v], t)) % 2 == charge[v]}


def boundary(x):
    return tuple(sum(x[i] for i in star) % 2 for star in stars)


def check():
    count = Counter()
    for a in words(6):
        left, right = local_row(0, a[:3]), local_row(1, a[3:])
        assert project(left, right) == {(v, tuple(a[i] for i in stars[v]))
                                       for v in vertices}
        count["coherent rows"] += 1

    odd = [c for c in words(4) if sum(c) % 2]
    masks = {boundary(x): x for x in words(6)}
    full = [{section(v, t, j) for v, t in ports} for j in range(2)]
    # A column in the active block and top in the other is maximal.
    # Inclusion for arbitrary subwords follows by monotonicity of project.
    for k, tau, charge, b in product(range(2), odd, odd, words(6)):
        blocks = full.copy()
        blocks[k] = {
            (v, t) for v, t in full[k]
            if sum(b[2*(i % 3) + a] for i, a in zip(parts[k][v], t)) % 2 == tau[v]
        }
        lifted = project(*blocks)
        mask = masks[tuple(x ^ y for x, y in zip(tau, charge))]
        raw = [b[2*(i % 3) + a] if i // 3 == k else 0
               for i in range(6) for a in range(2)]
        shifted = [value ^ mask[j // 2] for j, value in enumerate(raw)]
        assert lifted == column(shifted, charge)
        count["dominating columns"] += 1
        if not lifted <= column(raw, charge):
            count["failed designated witness without mask"] += 1

    assert tuple(count[key] for key in ("coherent rows", "dominating columns",
                                        "failed designated witness without mask")) == (64, 8192, 6880)
    print(dict(count))


if __name__ == "__main__":
    check()
