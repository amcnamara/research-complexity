"""Finite checks of the supervisor's normals and FACE projected consequences."""
from itertools import combinations, product
from random import Random


def vec(x):
    return tuple(x) + tuple(i*j for i, j in combinations(x, 2))


def normal(w, extra):
    # Negative square in the bit and pair coordinates.
    c = tuple(w) + tuple(-(1 << i) for i in range(extra))
    return tuple(-a*a for a in c) + tuple(-2*a*b for a, b in combinations(c, 2))


def projected(v, m, extra):
    return tuple(v[:m]) + tuple(z for z, (i, j) in zip(v[m+extra:],
        combinations(range(m+extra), 2)) if j < m)


def dot(a, b):
    assert len(a) == len(b)
    return sum(x*y for x, y in zip(a, b))


def basis(d, i):
    return tuple(int(j == i) for j in range(d))


def check_normal():
    # Includes zero weights, carries and the largest possible register value.
    for m, B in ((1, 2), (2, 2), (3, 1)):
        extra = (2*m*B).bit_length()
        for w in product(range(2*B+1), repeat=m):
            u = normal(w, extra)
            for x in product((0, 1), repeat=m):
                s = dot(w, x)
                hits = []
                for value in range(2**extra):
                    y = tuple((value >> k) & 1 for k in range(extra))
                    v = vec(x+y)
                    assert projected(v, m, extra) == vec(x)
                    assert dot(u, v) == -(s-value)**2
                    if dot(u, v) == 0:
                        hits.append(value)
                assert hits == [s]
    # A carry can make an auxiliary coordinate genuinely non-affine on C_3.
    carry = [sum(x) % 2 for x in product((0, 1), repeat=3)]
    assert sum((-1)**sum(x)*z for x, z in zip(product((0, 1), repeat=3), carry)) != 0
    print("Exact normal, unique register and non-affine carry checked")


def grid():
    m, B = 2, 2
    extra = (2*m*B).bit_length()
    d = len(normal([0]*m, extra))
    all_normals = [normal(w, extra) for w in product(range(2*B+1), repeat=m)]
    # The cross coordinate x_0 x_1 is at index m+extra, not next to the singles.
    visible = [i for i in range(d) if any(projected(basis(d, i), m, extra))]
    assert visible == [0, 1, m+extra]
    rng = Random(793)
    for _ in range(160):
        walls = []
        for _ in range(B):
            v = [rng.randint(-5, 5) for _ in range(d)]
            v[rng.choice(visible)] = 1
            walls.append(tuple(v))
        assert any(all(dot(u, v) for v in walls) for u in all_normals)
    # A single wall hits both weights 0 and 1 on the smaller grid.
    # With one retained bit and one register bit, -w^2 + w is identically
    # zero there despite a nonzero projection.
    bad = (2, 0, 1)
    assert all(dot(normal((w,), 1), bad) == 0 for w in (0, 1))
    print("160 wall lists passed. Size-two grid obstruction checked")


def invisible():
    # One visible segment, and one nonzero hidden direction orthogonal to
    # every encoding normal in this dimension. Their sum is a parallelogram.
    w, extra = (1, 2), 2
    u = normal(w, extra)
    d = len(u)
    hidden = tuple(4*a-b for a, b in zip(basis(d, 2), basis(d, 3)))
    assert any(hidden) and not any(projected(hidden, 2, extra))
    assert dot(u, hidden) == 0
    visible = basis(d, 0)
    assert dot(u, visible) < 0
    pts = {tuple(i*a+j*b for a, b in zip(visible, hidden))
           for i, j in product(range(2), repeat=2)}
    tied = [v for v in pts if dot(u, v) == 0]
    assert len(tied) == 2
    assert len({projected(v, 2, extra) for v in tied}) == 1
    # Check all projected sum generators from the product of the two faces.
    image = set()
    for x in product((0, 1), repeat=2):
        s = dot(w, x)
        p = vec(x+tuple((s >> j) & 1 for j in range(extra)))
        for q in tied:
            z = tuple(a+b for a, b in zip(p, q))
            assert dot(u, z) == 0
            image.add(projected(z, 2, extra))
    assert image == {vec(x) for x in product((0, 1), repeat=2)}
    print("Two auxiliary maximizers become one projected point, full sum image checked")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check_normal()
    grid()
    invisible()
