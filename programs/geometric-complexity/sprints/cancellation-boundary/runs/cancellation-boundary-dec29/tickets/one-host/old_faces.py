"""Check the exposed-face obstruction on the prescribed host and on a sum."""
from itertools import product
from math import prod
from dictionary import Face, binary_reading
from test_dictionary import config


def host(r=4):
    assert r == 4  # first prescribed order, fixed row numbering
    I = list(range(1, r+1))
    d = {(i, 3*i+offset) for i in I for offset in (2, 3)}
    cols = [(i, 3*i+4) for i in I]
    old = Face(22, I, d)
    new = Face(22, I, d.union(cols))
    base = [0]*(2*r)
    words = list(product((0, 1), repeat=2*r))

    def read(w):
        x = dict(zip(I, w[:r]))
        mate = {j: 1 for j in old.J}
        for (i, j), flag in zip(cols, w[r:]):
            mate[j] = i if flag else (i % r)+1
        full = binary_reading(new.h, config(new, x, mate))
        expanded = new.project(full)
        labels = new.reduce(expanded)
        a = sum(2*labels['w', i, j]-x[i]-labels['y', j, i] for i,j in cols)
        assert a == -sum(p != q for p,q in zip(w, w[r:]))
        assert (a == 0) == (tuple(w[:r]) == tuple(w[r:]))
        return tuple(old.project(expanded).values())

    origin = read(base)
    unit = []
    for i in range(2*r):
        b = base.copy()
        b[i] = 1
        unit.append(read(b))
    # Affine independence of interactions is not assumed. Verify every old
    # coordinate on every corner against its constant and singleton values.
    columns = [(j, v, [(i, u[j]-v) for i,u in enumerate(unit) if v != u[j]])
               for j,v in enumerate(origin)]
    for w in words:
        got = read(w)
        assert all(got[j] == v + sum(w[i]*d for i,d in changes)
                   for j,v,changes in columns)
    print(len(words), "core labels,", len(origin), "old entries,",
          2**r, "diagonal winners")


def signs(x):
    return (x > 0) - (x < 0)


def pairs(z):
    return (0, 1) if z == 0 else (int(z > 0),)


def sum_faces(add, r=4):
    """One block has old square plus add times the diagonal segment.

    Tilt directions can distinguish only the signs of u, v, u+v. [-2,2]
    includes strict witnesses in every sector and every boundary ray.
    """
    local = {(signs(u), signs(v), signs(u+v) if add else 0)
             for u, v in product(range(-2, 3), repeat=2)}
    assert len(local) == (13 if add else 9)
    faces = []
    for i, j, h in local:
        face = {(x + add*t, y + add*t)
                for x,y,t in product(pairs(i), pairs(j), pairs(h))}
        hits = {b for b in (0,1) if ((1+add)*b, (1+add)*b) in face}
        plus = max(x-y for x, y in face)
        minus = max(y-x for x, y in face)
        faces.append((len(hits), plus, minus))
    best = [0]*(r+1)
    for choice in product(faces, repeat=r):
        size = prod(t[0] for t in choice)
        if not size:
            continue
        # Even the best orientation of each contrast must pay.
        leak = sum(min(p, m) for _, p, m in choice)
        assert leak >= 0 and size <= 2**leak
        best[leak] = max(best[leak], size)
    assert best == [2**k for k in range(r+1)]
    print("diagonal addition", add, "face choices", len(faces)**r,
          "max hits", best)
    # The upper cover fixes the two observed coordinates to the same extremum
    # on r-k blocks. With the diagonal summand this pins its endpoints too.
    for k in range(r+1):
        keys = {word[:r-k] for word in product(range(2), repeat=r)}
        assert len(keys) == 2**(r-k)


def triangle():
    # In one block Q has two old endpoints and a new apex.
    for M in (1, 17, 2**31):
        Q = [(-M, 0, 0), (M, 0, 0), (0, 0, M)]
        assert [2*z-x-y for x,y,z in Q] == [M,-M,2*M]
        for u in (-1, 0, 1):
            old = [u*x for x,y,z in Q]
            assert (old[-1] == max(old)) == (u == 0)
    print("triangle apex projected to segment interior")


if __name__ == "__main__":
    host()
    sum_faces(0)
    sum_faces(3)
    triangle()
