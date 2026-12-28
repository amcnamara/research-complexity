"""Forced face witnesses, and deleting a redundant witness. No external packages."""

from collections import Counter
from blocks import check, chorded, disjoint, edge, witnesses, twos, theory


def torus(m):
    assert m >= 10 and not m % 2
    def v(i, j, part):
        return part*m*m + (i % m)*m + j % m
    g = [set() for _ in range(2*m*m)]
    mids = {}
    faces = []
    seen = Counter()
    for i in range(m):
        for j in range(m):
            corners = (v(i, j, 0), v(i+1, j, 1), v(i, j+1, 0),
                       v(i, j, 1), v(i-1, j, 0), v(i, j-1, 1))
            face = []
            for k, x in enumerate(corners):
                y = corners[(k+1) % 6]
                pair = tuple(sorted((x, y)))
                split = k in ((0, 2) if (i+j) % 2 == 0 else (3, 5))
                seen[pair] += 1
                if seen[pair] == 1:
                    if split:
                        mids[pair] = len(g)
                        g.append(set())
                        edge(g, x, mids[pair])
                        edge(g, y, mids[pair])
                    else:
                        edge(g, x, y)
                assert (pair in mids) == split
                face.append(x)
                if split:
                    face.append(mids[pair])
            assert len(face) == 8
            faces.append(face)
    assert set(seen.values()) == {2} and len(g) == 3*m*m
    return g, faces


def switched(g, x, y):
    n = len(g)
    h = disjoint(g, g)
    for s in (0, n):
        h[x+s].remove(y+s)
        h[y+s].remove(x+s)
    edge(h, x, y+n)
    edge(h, y, x+n)
    return h


def check_torus(m):
    g, faces = torus(m)
    check(g, 8)
    opp = {}
    for face in faces:
        for i, x in enumerate(face):
            if len(g[x]) == 2:
                y = face[(i+4) % 8]
                assert y not in opp and len(g[y]) == 3
                opp[y] = x
    assert len(opp) == 2*m*m
    for x in range(len(g)):
        assert witnesses(g, x) == ({opp[x]} if x in opp else set())
    v, w = faces[0][:2]
    h = switched(g, v, w)
    check(h, 8)
    failed = {x for x in range(len(h)) if x % len(g) in opp and not witnesses(h, x)}
    assert len(failed) == 8
    assert all(not witnesses(h, x) for x in range(len(h)) if x % len(g) not in opp)
    print("period", m, "order", len(g), "unique successes", len(opp), "lost across lift", len(failed))


def decorated(m):
    g, faces = torus(m)
    xs = {f[1] for i, f in enumerate(faces) if sum(divmod(i, m)) % 2 == 0}
    for x in sorted(xs):
        g.append(set())
        edge(g, x, len(g)-1)
    expected = {}
    for i, face in enumerate(faces):
        j = 4 if sum(divmod(i, m)) % 2 == 0 else 7
        y = face[j]
        assert len(g[y]) == 2
        r = face[(j + 4) % 8]
        assert g[r] & xs and r not in expected
        expected[r] = y
    for r, y in expected.items():
        assert witnesses(g, r) == {y}
    assert len(expected) == m*m
    print("pendant variant", m, "order", len(g), "forced faces", len(expected))


def trial(g, x, a, b):
    before, after = witnesses(g, x), witnesses(switched(g, a, b), x)
    images = {r % len(g) for r in after}
    assert images <= before
    books = [{}, {}, {}]
    assert theory(disjoint(g, g), x, books) == theory(switched(g, a, b), x, books)
    return len(before), len(images)


def main():
    for m in (10, 12, 18, 30, 42):
        check_torus(m)
        decorated(m)
    # The midpoint of the two-edge path reaches both long-path midpoints.
    h = twos(3)
    assert trial(h, 0, 1, min(h[1])) == (2, 1)
    assert trial(h, 0, 0, 3) == (2, 0)
    k = chorded(30)
    partial = [(i, j) for i in range(1, 30) for j in sorted(k[i])
               if i < j and 0 < trial(k, 0, i, j)[1] < 8]
    assert partial and trial(k, 0, 0, 1) == (8, 0)
    print("cubic partial loss at zero", partial[0], trial(k, 0, *partial[0]))


if __name__ == "__main__":
    main()
