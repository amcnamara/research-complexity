"""Exact piecewise linear checks for the local model in box.md. No dependencies."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations

XY, XZ, STRIP = range(3)


def edges(poly):
    return zip(poly, poly[1:] + poly[:1])


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[j] * b[k] - a[k] * b[j]
                 for j, k in ((1, 2), (2, 0), (0, 1)))


def normal(tri):
    a, b, c = tri
    return cross(sub(b, a), sub(c, a))


def cut(p, q, tri):
    """All extreme points of [p,q] intersected with a closed oriented triangle."""
    n = normal(tri)
    assert dot(n, n)
    lo, hi = Q(0), Q(1)
    plane = [dot(n, sub(u, tri[0])) for u in (p, q)]
    if plane[0] != plane[1]:
        lo = hi = Q(plane[0], plane[0] - plane[1])
        if not 0 <= lo <= 1:
            return set()
    elif plane[0]:
        return set()
    for a, b in edges(tri):
        inward = cross(n, sub(b, a))
        start, end = (dot(inward, sub(u, a)) for u in (p, q))
        if start == end and start < 0:
            return set()
        if start < end:
            lo = max(lo, Q(-start, end - start))
        if start > end:
            hi = min(hi, Q(start, start - end))
    if hi < lo:
        return set()
    return {tuple(x + r * d for x, d in zip(p, sub(q, p))) for r in (lo, hi)}


def connector(t, u):
    # First coordinate is the connector coordinate, with seams at 0 and 1.
    if u >= 4*t - 2:
        return t, 2*t, u - 2*t
    return t, u + 2*(1-t), -2*(1-t)


def mesh():
    """Return (abstract patch, belongs to inner disk, oriented triangle)."""
    for lo, hi in ((-2, -1), (-1, 1), (1, 2)):
        inside = lo == -1
        for tag, x1, x2, core in ((XY, -3, 1, True), (XY, 1, 2, False),
                                  (XZ, -2, -1, False), (XZ, -1, 3, True)):
            poly = [(x, u, 0) if tag == XY else (x, 0, u)
                    for x, u in ((x1, lo), (x2, lo), (x2, hi), (x1, hi))]
            for i in (1, 2):
                yield tag, core and inside, (poly[0], poly[i], poly[i+1])
        a, b = Q(lo+2, 4), Q(hi+2, 4)
        for corners in (((0, lo), (a, lo), (b, hi), (0, hi)),
                        ((a, lo), (1, lo), (1, hi), (b, hi))):
            poly = list(dict.fromkeys(connector(t, u) for t, u in corners))
            for i in range(1, len(poly)-1):
                tri = (poly[0], poly[i], poly[i+1])
                assert all(y + z in (lo, hi) for _, y, z in tri)
                yield STRIP, inside, tri


def identify(tag, v, perm=(0,), sheet=0):
    # Coordinates in one model torus with connector running from x=3 to x=4.
    x, y, z = v
    if tag == STRIP:
        x += 3
    # Crossing the far seam from the connector sends the initial box
    # to the next one. The two rectangle tags in a lifted disk have
    # different box locations when the core moves this sheet.
    box = perm[sheet] if tag == XY or x == 4 else sheet
    return (box, -3 if x == 4 else x, y, z)


def topology(faces, expected_chi, cycles, perm=(0,), sheet=0):
    """Cancel interior edges, checking opposite incidences even at the seams."""
    all_edges = defaultdict(list)
    verts = set()
    for tag, tri in faces:
        for p, q in edges(tri):
            a, b = identify(tag, p, perm, sheet), identify(tag, q, perm, sheet)
            verts.update((a, b))
            all_edges[tuple(sorted((a, b)))].append((a, b, tag, p, q))
    assert len(verts) - len(all_edges) + len(faces) == expected_chi
    boundary = []
    successor = {}
    for incidence in all_edges.values():
        a, b, tag, p, q = incidence[0]
        if len(incidence) == 1:
            assert a not in successor
            successor[a] = b
            boundary.append((tag, p, q))
        else:
            assert len(incidence) == 2 and incidence[1][:2] == (b, a)
    assert set(successor) == set(successor.values())
    while successor:
        start = next(iter(successor))
        v = successor.pop(start)
        while v != start:
            v = successor.pop(v)
        cycles -= 1
    assert cycles == 0
    return boundary


def in_same_chart(i, j):
    return (i == STRIP) == (j == STRIP)


def embedded_annulus(outer):
    # Faces in different charts meet only on the glued seams. Those are
    # matched edge by edge by topology(), with disjoint seam interiors.
    for (i, tri), (j, face) in combinations(outer, 2):
        if in_same_chart(i, j):
            hits = set()
            for src, tgt in ((tri, face), (face, tri)):
                for p, q in edges(src):
                    hits.update(cut(p, q, tgt))
            assert hits == set(tri).intersection(face)
            if i != j:
                assert not hits


def intersections(inner, path):
    """Count only transverse crossings, rejecting all triangle and arc ties."""
    result = []
    for i, tri in inner:
        for j, p, q in path:
            if not in_same_chart(i, j):
                continue
            for point in cut(p, q, tri):
                assert point != p and point != q
                n = normal(tri)
                assert all(dot(cross(n, sub(b, a)), sub(point, a)) > 0
                           for a, b in edges(tri))
                signed = dot(n, sub(q, p))
                assert signed
                result.append((i, j, point, 1 if signed > 0 else -1))
    return sorted(result)


def check():
    pieces = list(mesh())
    all_faces = [(i, t) for i, _, t in pieces]
    inner = [(i, t) for i, k, t in pieces if k]
    outer = [(i, t) for i, k, t in pieces if not k]
    old = topology(inner, 1, 1)
    wide = topology(all_faces, 1, 1)
    collar = topology(outer, 0, 2)
    assert set(collar) == set(wide) | {(i, q, p) for i, p, q in old}
    embedded_annulus(outer)
    # The bottom side goes in direction -y. Check the meridian disk as well.
    d = Q(1, 4)
    square = [(0, d, 1-d), (0, -d, 1-d), (0, -d, 1+d), (0, d, 1+d)]
    disk = [(XZ, (p, q, (0, d/3, 1+d/5))) for p, q in edges(square)]
    assert intersections(disk, old) == [(XZ, XZ, (0, 0, 1), 1)]
    meridian = [(XZ, p, q) for p, q in edges(square)]
    mu = intersections(inner, meridian)
    lam = intersections(inner, wide)
    assert mu == [(XZ, XZ, (0, 0, 1-d), 1)]
    assert lam == [(XY, XZ, (-2, 0, 0), -1), (XZ, XY, (2, 0, 0), -1)]
    return mu, lam


if __name__ == "__main__":
    tables = check()
    print("inner and outer PL disks, annulus, seams and square checked")
    for name, table in zip(("meridian", "parallel"), tables):
        for i, j, point, sign in table:
            print(name, i, j, tuple(map(str, point)), sign)
