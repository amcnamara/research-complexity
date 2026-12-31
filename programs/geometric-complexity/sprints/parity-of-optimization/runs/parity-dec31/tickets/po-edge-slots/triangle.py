"""Exact fan sweep for one published triangle with the K4 matching readings."""
from functools import cmp_to_key
from itertools import combinations, product
from math import gcd

Z, A, B, C, E = (0, 0), (1, 0), (0, 1), (3, 2), (2, 3)
FACES = ((C, Z), (E, A), (E, A, B), (C, Z, E, A, B))
TRI = (Z, A, B)


def dot(x, y):
    return x[0]*y[0] + x[1]*y[1]


def plus(x, y):
    return x[0]+y[0], x[1]+y[1]


def diff(x, y):
    return x[0]-y[0], x[1]-y[1]


def primitive(x):
    g = gcd(*x)
    assert g
    return x[0]//g, x[1]//g


def residue(x):
    return (x[0] % 2) + 2*(x[1] % 2)


def order(x, y):
    def half(v):
        return int(v[1] < 0 or (v[1] == 0 and v[0] < 0))

    return half(x)-half(y) or x[1]*y[0]-x[0]*y[1]


def cycle(rays):
    r = sorted(set(map(primitive, rays)), key=cmp_to_key(order))
    assert all(x[0]*y[1] > x[1]*y[0] for x, y in zip(r[-1:]+r[:-1], r))
    return r


def normals(vectors):
    return [(x, y) for u in vectors for v in vectors if u != v
            for x, y in [(u[1]-v[1], v[0]-u[0])]]


def vertex(face, w):
    vals = [dot(x, w) for x in face]
    assert vals.count(max(vals)) == 1
    return face[vals.index(max(vals))]


def winners(w):
    return tuple(vertex(f, w) for f in (*FACES, TRI))


def steps(rays):
    for k, w in enumerate(rays):
        yield w, plus(rays[k-1], w), plus(w, rays[(k+1) % len(rays)])


def test():
    rays = cycle(normals(FACES[-1]))
    true, sectors = [], {0: [], 1: [], 2: []}
    for w, l, r in steps(rays):
        left, right = winners(l), winners(r)
        jumps = [gcd(*diff(x, y)) for x, y in zip(left, right)]
        row = tuple(t % 2 for t in jumps[:4])
        for v in (w, l, r):
            a, b = v
            assert max(dot(p, v) for p in FACES[-1]) == max(0, a, b)+2*max(0, a+b)
        for x, y in zip(left, right):
            assert dot(x, w) == dot(y, w)
        slots = []
        for v, side in ((l, left), (r, right)):
            u, _, h, root, winner = side
            assert residue(root) == residue(winner)
            slots.append((residue(u), residue(h)))
            # Common padding max(max(0,2a),a) at both slots. The inner
            # upper envelope and the whole pad have the same even slopes.
            pad = (2*int(v[0] > 0), 0)
            assert dot(pad, v) == max(0, 2*v[0], v[0])
            assert (residue(plus(u, pad)), residue(plus(h, pad))) == slots[-1]
        if jumps[4]:
            assert row == (0, 0, 0, 1) and jumps[0] == jumps[2] == 0
            assert (left[3] == left[0]) != (right[3] == right[0])
            assert slots[0] == slots[1] and set(slots[0]) == {residue(left[4]), residue(right[4])}
            true.append(w)
        else:
            assert row[3] == 0
            if any(row) or left[3] != right[3]:
                sectors[residue(left[4])].append((w, row[:3], *slots))
    assert set(true) == {(0, -1), (-1, 0), (1, 1)}
    for word, rows in sectors.items():
        print("sector", word, "ray, three earlier jump bits, incoming and outgoing slots", rows)
    # Orientation reversal for A, direct nonzero to nonzero for Z.
    assert any(s == t == (1, 1) and w == (1, -1) for w, _, s, t in sectors[1])
    assert any(s == (0, 1) and t == (0, 2) or s == (0, 2) and t == (0, 1)
               for _, _, s, t in sectors[0])
    assert {r for _, r, _, _ in sectors[1]} >= {(1, 0, 0), (0, 1, 1)}
    assert len({(r[0], r[2]) for _, r, _, _ in sectors[1]} - {(0, 0)}) >= 2
    # Projection of three disjoint K4 matching scores is injective on
    # differences over F2. Adding 5 times the base score clears signs.
    edges = set()
    for matching in (((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))):
        assert sorted(i for e in matching for i in e) == list(range(4))
        edges.update(matching)
    assert edges == set(combinations(range(4), 2))
    assert all(5-i-j >= 0 for i, j in FACES[-1])
    for base, a, b in product(range(-3, 4), repeat=3):
        lifted = max((5-i-j)*base+i*a+j*b for i, j in FACES[-1])
        assert lifted == max(base, a, b)+2*max(2*base, a+b)
    print("true rays", len(true), "lift checks", 7**3)


if __name__ == "__main__":
    test()
