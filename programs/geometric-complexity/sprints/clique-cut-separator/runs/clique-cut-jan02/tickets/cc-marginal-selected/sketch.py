"""Exact two-reading tests of price bases, break rays and interpolation."""
from itertools import combinations, product
from math import gcd
from random import Random

# The small band has two low digits, centered codes scaled by 16.
def codes(n):
    rows = []
    for v in range(4):
        x = v+n
        d = [((x >> i & 1)-(v >> i & 1)) for i in range(2)]
        t = [-d[0]*8, 16*(x//4)-4*n]
        s = 16*((x >> 1 & 1)+(v >> 1 & 1)-1)
        assert 16*d[1] == t[0]-2*t[1]
        rows.append((*t, s))
    assert all(sum(col) == 0 for col in zip(*rows))
    return rows


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def image(A, z):
    return tuple(dot(row, z) for row in A)


def ray(v):
    n = gcd(*v)
    return (-v[1]//n, v[0]//n)


def norm(A, u):
    return sum(abs(dot(c, u)) for c in zip(*A))


def experiment(seed):
    rng = Random(seed)
    blocks = [{}, {}]
    corners = list(product((-1, 1), repeat=3))
    zlist = codes(1)+codes(3)
    for i in range(28):
        magnitude = 2**50 if i == 0 else 1
        A = [[rng.randrange(-9, 10)*magnitude for _ in range(3)] for _ in range(2)]
        vectors = [image(A, z) for z in corners]
        assert any(det(x, y) for x, y in combinations(vectors, 2))
        blocks[0][i] = A
        blocks[1][i] = vectors
    matrices, vectors = blocks
    left = set(matrices)
    protected = set()
    bases = []
    for _ in range(10):
        a, b = max(combinations([(i, v) for i in left for v in vectors[i]], 2),
                   key=lambda xy: abs(det(xy[0][1], xy[1][1])))
        batch = {a[0], b[0]}
        bases.append(batch)
        protected.update(batch)
        left -= batch
    # All candidate break rays using either signed residue and every carry.
    rays = set()
    for i, A in matrices.items():
        normals = list(zip(*A))
        if i in protected:
            normals += [image(A, [x+y for x, y in zip(z, c)])
                        for z, c in product(zlist, corners)]
        for v in normals:
            if any(v):
                x, y = ray(v)
                rays.update(((x, y), (-x, -y)))
    # Two independent choices per edge, then one fixed orientation.
    raw = {i: [image(A, rng.choice(codes(n))) for n in (1, 3)]
           for i, A in matrices.items()}
    x = {i: rng.randrange(2) for i in matrices}
    failed = 0
    for u in rays:
        costs = {i: norm(A, u) for i, A in matrices.items()}
        peak = max(costs[i] for i in left)
        assert all(2*max(costs[i] for i in packet) >= peak for packet in bases)
        credit = sum(max(0, dot(raw[i][x[i]], u)+costs[i]) for i in protected)
        for flag in (False, True):
            # Twice the forecast, with half the radius kept for interpolation.
            bill = 2*credit+sum(2*dot(raw[i][x[i] if flag else 0], u)+costs[i]
                                for i in left)
            if bill < 0:
                failed += 1
                continue
            # Check the residual margin pays every perturbation up to 1/64.
            dev = sum(abs(dot(raw[i][0], u)-dot(raw[i][1], u)) for i in left)
            assert dev <= 32*sum(costs[i] for i in left)
    # Forcing each edge to take its minimum destroys the payment.
    u = (1, 0)
    costs = {i: norm(A, u) for i, A in matrices.items()}
    low = {i: min(dot(image(A, z), u) for z in codes(1)) for i, A in matrices.items()}
    assert all(low[i] <= -costs[i] for i in protected)
    assert sum(2*low[i]+costs[i] for i in left) < 0
    return 2*len(rays), failed


if __name__ == "__main__":
    results = [experiment(s) for s in range(16)]
    assert any(not f for _, f in results)
    print("direction tests", sum(n for n, _ in results),
          "failed directions", sum(f for _, f in results),
          "successful samples", sum(not f for _, f in results), "of", len(results))
