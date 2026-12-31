"""Small checks on the geometry of the level restriction. No price search."""
from collections import Counter
from itertools import combinations, product
from random import Random


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def cube():
    # Two counters, each with three bits, allow any affine binary-coefficient
    # sum on three bits. Small parameters check identities, not asymptotics.
    rows = list(product((0, 1), repeat=4))
    tight, excluded, hidden = 0, 0, 0
    for c, d in product(rows, repeat=2):
        first = c + (-1, -2, -4, 0, 0, 0)
        second = d + (0, 0, 0, -1, -2, -4)
        for x in product((0, 1), repeat=3):
            payload = (1,) + x
            count = 0
            for y in product((0, 1), repeat=6):
                z = payload + y
                u = dot((1, 2, 4), y[:3])
                v = dot((1, 2, 4), y[3:])
                gz = (dot(first, z), dot(second, z))
                assert gz == (dot(c, payload) - u, dot(d, payload) - v)
                if dot(gz, gz):
                    excluded += 1
                    continue
                tight += 1
                count += 1
                compressed = payload + (u, v)
                for col in (c + (-1, 0), d + (0, -1)):
                    assert all(t * dot(compressed, col) == 0 for t in compressed)
                # A moment can have nonzero hidden coordinates even though
                # a row under consideration projects to zero.
                if x == (0, 0, 0) and (u or v):
                    hidden += 1
            assert count == 1
    assert (tight, excluded, hidden) == (2048, 129024, 192)
    return tight, excluded


def change():
    # Invertible 2x2 lower block. Count every 2x2 top block over F_5.
    p = 5
    blocks = list(product(range(p), repeat=4))
    counts = Counter()
    for a, b, c, d in blocks:
        det = (a*d - b*c) % p
        if det == 0:
            continue
        f = pow(det, -1, p)
        for x, y, z, w in blocks:
            i, j, k, l = key = tuple(e * f % p for e in (
                x*d - y*c, y*a - x*b, z*d - w*c, w*a - z*b))
            assert (i*a+j*c) % p == x and (i*b+j*d) % p == y
            assert (k*a+l*c) % p == z and (k*b+l*d) % p == w
            counts[key] += 1
    assert len(counts) == 625 and set(counts.values()) == {480}
    return sum(counts.values())


def dim(vectors, p):
    basis = {}
    for v in vectors:
        for i in range(len(v)):
            t = v[i]
            if t % p == 0:
                continue
            if i not in basis:
                basis[i] = tuple(x * pow(t, -1, p) % p for x in v)
                break
            v = tuple((x - t*y) % p for x, y in zip(v, basis[i], strict=True))
    return len(basis)


def ranks():
    # Symmetric spaces sampled over F_7 in dimension three. For each space
    # test every evaluation point, including the probability estimate.
    p = 7
    pts = list(product(range(p), repeat=3))
    rng = Random(20261231)

    def matrix(v):
        a, b, c, d, e, f = v
        return (a, b, c), (b, d, e), (c, e, f)

    spaces = 0
    units = [tuple(int(i == j) for j in range(6)) for i in range(6)]
    for rows in [s for k in range(1, 7) for s in combinations(units, k)] + [
            [tuple(rng.randrange(p) for _ in range(6)) for _ in range(k)]
            for k in range(1, 7) for _ in range(20)]:
        r = dim(rows, p)
        mats = [matrix(v) for v in rows]
        hist = Counter(dim([tuple(dot(t, z) for t in m) for m in mats], p)
                       for z in pts)
        q = max(hist)
        assert r <= q + q*q
        assert (len(pts) - hist[q]) * p <= q * len(pts)
        spaces += 1
    assert spaces == 183
    return spaces * len(pts)


if __name__ == "__main__":
    print("tight, excluded", cube())
    print("conditioned blocks", change())
    print("symmetric evaluations", ranks())
