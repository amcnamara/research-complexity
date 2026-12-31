"""Exact finite identities for linear images of apex normals."""
from fractions import Fraction as F
from itertools import combinations, product


def words(n):
    return product((0, 1), repeat=n)


def normal(x):
    return (1,) + tuple(-v for v in x) + tuple(-i*j for i, j in combinations(x, 2))


def dot(v, w):
    return sum(a*b for a, b in zip(v, w, strict=True))


def legal(rows, k):
    # A vector-valued quadratic on Boolean words induces a single linear
    # map on the coordinates of H. Test by its affine and mixed differences.
    z = (0,) * k
    basis = [tuple(int(i == j) for i in range(k)) for j in range(k)]
    singles = [tuple(t - b for t, b in zip(rows[x], rows[z])) for x in basis]
    pairs = []
    for i, j in combinations(range(k), 2):
        double = tuple(a+b for a, b in zip(basis[i], basis[j]))
        pairs.append(tuple(t-b-u-v for t, b, u, v in
                           zip(rows[double], rows[z], singles[i], singles[j])))
    columns = tuple(zip(rows[z], *singles, *pairs))
    for x, y in rows.items():
        one, *negative = normal(x)
        assert tuple(dot(col, (one, *(-a for a in negative))) for col in columns) == y


def checks(n):
    unit = normal((0,) * n)
    # All extra directions can have rational weights and nonzero height.
    interior = tuple(F(sum(c), 3) for c in zip(*(normal(x) for x in words(n))))
    rows = [{}, {}, {}]
    for z in words(n+1):
        x, b = z[:-1], z[-1]
        rows[0][z] = tuple(a+b*t for a, t in zip(normal(x), interior))
        rows[1][z] = tuple(a+b*(sum(x)-1)*t for a, t in zip(normal(x), unit))
        rows[2][z] = normal(tuple(i ^ b for i in x))
    for image in rows:
        legal(image, n+1)
    assert rows[1][(0,) * n + (1,)] == (0,) * len(unit)
    for x in words(n):
        for p in (2, 41, 157):
            # A prescribed simple price with gaps equal to scaled distances.
            w = tuple(F(v, 2**p) for v in
                      (sum(x), *(2*i-1 for i in x), *((0,) * (len(unit)-1-n))))
            for image in rows:
                h = image[x+(0,)]
                assert h == normal(x) and h[0] == 1 and dot(h, w) == 0
                assert all(dot(v, w) >= 0 for v in image.values())
    return len(rows) * 2**(n+1), len(rows) * 3 * 2**n


if __name__ == "__main__":
    total = [checks(n) for n in range(2, 6)]
    print("normal identities, wall tests", tuple(map(sum, zip(*total))))
