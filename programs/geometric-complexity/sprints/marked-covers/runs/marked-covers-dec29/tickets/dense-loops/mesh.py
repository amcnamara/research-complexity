"""Local exterior templates from grid.md. Coordinates in twelfths of a grid unit."""

from collections import Counter, defaultdict
from itertools import product


U = 12


def mean(points):
    total = tuple(map(sum, zip(*points)))
    assert all(v % len(points) == 0 for v in total)
    return tuple(v // len(points) for v in total)


def edges(face):
    return zip(face, face[1:] + face[:1])


def prisms(x, y, z, active):
    """Cut the active coordinate versus y by both diagonals."""
    def pt(a, b, c):
        if active == "z":
            a, c = c, a
        return U*x + a, U*y + b, U*z + c

    corners = [(0, 0), (0, U), (U, U), (U, 0)]
    for p, q in edges(corners):
        yield tuple(pt(*v, h) for h in (0, U) for v in (p, q, (U//2, U//2)))


def faces(prism):
    yield prism[:3]
    yield prism[3:]
    for i, j in edges((0, 1, 2)):
        yield prism[i], prism[j], prism[j+3], prism[i+3]


def tetrahedra(prism):
    for face in faces(prism):
        for p, q in edges(face):
            yield mean(prism), mean(face), p, q


def det(tet):
    a, b, c = (tuple(i-j for i, j in zip(p, tet[0])) for p in tet[1:])
    return sum(a[i] * (b[j]*c[k] - b[k]*c[j]) for i, j, k in
               [(0, 1, 2), (1, 2, 0), (2, 0, 1)])


def check_cubes():
    seams = []
    for active in ["x", "z"]:
        mesh = list(prisms(0, 0, 0, active))
        for prism in mesh:
            # A translated square side or a miter plane is an integral
            # translate of one of these five planes.
            coords = [(x, y, z, a+y, a-y) for x, y, z in prism
                      for a in [x if active == "x" else z]]
            for row in zip(*coords):
                assert not any(min(row) < v < max(row) for v in (-U, 0, U, 2*U))
        tets = [tet for prism in mesh for tet in tetrahedra(prism)]
        volumes = [abs(det(tet)) for tet in tets]
        assert len(tets) == 72 and min(volumes) > 0 and sum(volumes) == 6 * U**3
        tri = Counter(tuple(sorted(tet[:i]+tet[i+1:])) for tet in tets for i in range(4))
        assert set(tri.values()) == {1, 2}
        for side in [0, U]:
            seams.append({tuple((x, z) for x, _, z in f) for f, count in tri.items()
                          if count == 1 and all(y == side for _, y, _ in f)})
        assert all(any(len({p[i] for p in face}) == 1 and face[0][i] in (0, U)
                       for i in range(3)) for face, count in tri.items() if count == 1)
    assert all(side == seams[0] and len(side) == 4 for side in seams)
    print("both active coordinates: 72 nondegenerate tetrahedra, common height faces")


def center(side, y, sign):
    """Moving crossing center in twelfths, side 0 left, 1 right."""
    x = U*(4 + 8*side) + (1-2*side)*min(8*U, max(0, y-4*U))
    z = sign*(2*side-1)*min(y, 16*U-y, 4*U)
    return x, z


def check_tube(sign):
    """sign = 0 for a top cap, otherwise either signed crossing."""
    height = 16 if sign else 8
    used = Counter()
    boundary = {}
    for y in range(height):
        active = "z" if sign and (y < 4 or y >= 12) else "x"
        for x, z in product(range(16), range(-8, 8)):
            for prism in prisms(x, y, z, active):
                if sign:
                    # Each vertex has height y, y+1/2 or y+1.
                    def inside(p, side):
                        a, t, c = p
                        u, v = center(side, t, sign)
                        return max(abs(a-u), abs(c-v)) <= U

                    keep = any(all(inside(p, i) for p in prism) for i in [0, 1])
                else:
                    # Each cap cube is wholly in or wholly out.
                    keep = (-1 <= z < 1 and
                            (3 <= x < 13 and 3 <= y < 5 or
                             (3 <= x < 5 or 11 <= x < 13) and 4 <= y < 8))
                if keep:
                    for face in faces(prism):
                        key = tuple(sorted(face))
                        used[key] += 1
                        boundary[key] = face
    assert set(used.values()) == {1, 2}
    skin = [boundary[key] for key, count in used.items() if count == 1 and
            not any(all(p[1] == h for p in key) for h in (0, U*height))]
    ec = Counter(tuple(sorted(e)) for face in skin for e in edges(face))
    expected = set()
    ports = {}
    for y in ([0, height] if sign else [height]):
        for x in [4, 12]:
            rim = [(U*(x+a), U*y, U*b) for a, b in
                   [(-1,-1), (0,-1), (1,-1), (1,0), (1,1), (0,1), (-1,1), (-1,0)]]
            for p in rim:
                ports[p] = (x, y)
            expected.update(tuple(sorted(e)) for e in edges(rim))
    assert set(ec.values()) == {1, 2}
    assert {e for e, count in ec.items() if count == 1} == expected
    adj = defaultdict(set)
    for p, q in ec:
        adj[p].add(q)
        adj[q].add(p)
    unseen = set(adj)
    joins = set()
    while unseen:
        todo = [next(iter(unseen))]
        cc = set()
        while todo:
            p = todo.pop()
            if p in cc:
                continue
            cc.add(p)
            todo.extend(adj[p])
        unseen -= cc
        assert len(cc) - sum(p in cc for p, _ in ec) + sum(f[0] in cc for f in skin) == 0
        joins.add(tuple(sorted({ports[p] for p in cc if p in ports})))
    assert joins == ({((4, 0), (12, 16)), ((4, 16), (12, 0))} if sign
                     else {((4, 8), (12, 8))})
    print(f"sign={sign} side_faces={len(skin)} joined_rims={sorted(joins)}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    check_cubes()
    for s in [0, 1, -1]:
        check_tube(s)
