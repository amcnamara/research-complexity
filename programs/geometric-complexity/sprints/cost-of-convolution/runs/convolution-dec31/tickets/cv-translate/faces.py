"""Exact tests of the face grouping and the difference between two readings.

The lifted simplex maps to a simplex with one duplicated corner and a
hidden vertex at the center. Integers record unnormalized barycentric data.
"""

from itertools import combinations
from math import comb


def subsets(items):
    for j in range(len(items) + 1):
        yield from map(frozenset, combinations(items, j))


def face_groups(d):
    n = d + 1
    corners = frozenset(range(n))
    images = [frozenset([i]) for i in range(n)] + [frozenset([0]), corners]
    # Facet rows forbid a vertex. Repeat the center row, then add one
    # redundant inequality whose tightness forbids the first two vertices.
    forbidden = [frozenset([i]) for i in range(n + 2)]
    forbidden.extend([forbidden[-1], frozenset([0, 1])])
    faces = [face for face in subsets(corners) if face]
    groups = {face: [] for face in faces}
    for label in subsets(range(len(forbidden))):
        left = set(range(n + 2)).difference(*(forbidden[j] for j in label))
        if not left:
            continue
        tag = frozenset().union(*(images[i] for i in left))
        visible = frozenset().union(*(images[i] for i in left if i != n + 1))
        weight = (-1) ** (n + 1 + len(label))
        groups[tag].append((weight, visible, n + 1 in left))
    point_checks = 0
    for face, terms in groups.items():
        assert sum(w for w, _, _ in terms) == (-1) ** (len(face) - 1)
        for support in faces:
            for high in sorted(support):
                # One larger coordinate distinguishes the sample from the center.
                for boost in (0, 1):
                    x = [int(i in support) + boost * int(i == high) for i in range(n)]
                    value = 0
                    for w, visible, center in terms:
                        missing = [x[i] for i in corners - visible]
                        # For a hidden center the omitted coordinates must
                        # all be equal to the smallest visible-or-omitted value.
                        if support <= visible or (center and all(y == min(x) for y in missing)):
                            value += w
                    assert value == (-1) ** (len(face) - 1) * int(support <= face)
                    point_checks += 1
    return sum(map(len, groups.values())), len(groups), point_checks


def marked_bits(k):
    # Use the full equal-size antichain as simplex vertices.
    codes = list(map(frozenset, combinations(range(k), k // 2)))
    assert len(codes) == comb(k, k // 2)
    for j in range(k):
        assert any(j in code for code in codes)
        assert any(j not in code for code in codes)
    surviving = {I: frozenset(i for i, code in enumerate(codes) if I <= code)
                 for I in subsets(range(k))}
    assert all(surviving[code] == {i} for i, code in enumerate(codes))
    assert sum(bool(left) for left in surviving.values()) < 2 ** len(codes) - 1
    return len(codes), sum(bool(left) for left in surviving.values())


def local_only():
    # R=[0,8], Q=C=[0,4]. Six simplex vertices, with five extra
    # marked rows cutting two singletons and a cycle of three edges.
    values = (0, 4, 1, 2, 3, 2)
    marks = ({0}, {1}, {2, 3}, {3, 4}, {2, 4})
    domains = []
    for label in subsets(range(len(marks))):
        left = set(range(len(values))).intersection(*(marks[j] for j in label))
        if not left:
            continue
        # Endpoints read directly off the supplied increasing intervals.
        images = sorted(values[i] for i in left)
        domains.append((-images[-1], 8 - images[0], (-1) ** (5 + len(label))))
    def total(x2):
        return sum(w for l, r, w in domains if 2 * l <= x2 <= 2 * r)
    assert len(domains) == 9
    # Every endpoint is integral. Doubled midpoints and endpoints
    # cover all the cells and one exterior region on either side.
    assert all(total(x) == int(0 <= x <= 8) for x in range(-1, 10))
    assert total(-6) == total(14) == 1
    assert total(-9) == total(17) == 0
    print("partial Euler discrepancies at doubled sample points",
          [(x, total(x)) for x in range(-9, 18) if total(x) != int(0 <= x <= 8)])


if __name__ == "__main__":
    local_only()
    for dim in range(1, 6):
        print("dim, feasible labels, groups, point checks", dim, *face_groups(dim))
    for bits in range(4, 9):
        print("marked rows, corners, feasible labels", bits, *marked_bits(bits))
