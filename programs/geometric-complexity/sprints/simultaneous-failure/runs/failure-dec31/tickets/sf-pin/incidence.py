"""Exact incidence checks on sums of a square and triangles of three sizes."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def verify(m):
    # C = unit square, Q = triangle with axes of length m. Each entry
    # gives a vertex of R = C + Q and its Q component. Consecutive facets
    # below are tight at the corresponding vertex, including wraparound.
    r = [(0, 0), (m + 1, 0), (m + 1, 1), (1, m + 1), (0, m + 1)]
    q = [(0, 0), (m, 0), (m, 0), (0, m), (0, m)]
    # Outward normals, supports on C and Q, and full range on R.
    facets = [
        (-1, 0, 0, 0, m + 1),
        (0, -1, 0, 0, m + 1),
        (1, 0, 1, m, m + 1),
        (1, 1, 2, m, m + 2),
        (0, 1, 1, m, m + 1),
    ]

    def gaps(point, body):
        x, y = point
        return tuple(F((c if body != "Q" else 0) + (s if body != "C" else 0)
                       - u * x - v * y, width) for u, v, c, s, width in facets)

    rv = [gaps(x, "R") for x in r]
    qv = [gaps(y, "Q") for y in q]
    cv = [gaps(x, "C") for x in product((0, F(1, 2), 1), repeat=2)]
    delta = min(z for x in rv for z in x if z > 0)
    assert delta == F(1, m + 2)
    assert all(0 <= z <= 1 for x in rv + qv + cv for z in x)
    assert all(x[i] == x[(i + 1) % 5] == 0 for i, x in enumerate(rv))
    scale = 12 / delta
    cutoff = F(1, 4)
    weights = (0, F(1, 8), cutoff, cutoff + F(1, 10**20), 1, m + 2, 10**30)
    triples = list(combinations_with_replacement(range(5), 3))
    # Use the same heavy vertex whenever a column recurs.
    columns = [(t, max(t, key=t.count)) for t in triples]
    hits = losses = boundary = 0
    for i, a, b in product(range(5), weights, weights):
        j = (i + 1) % 5

        def compare(gap):
            old = a * gap[i] + b * gap[j]
            new = (a if a > cutoff else 0) * gap[i] + (b if b > cutoff else 0) * gap[j]
            return old, new

        target = [compare(x) for x in cv]
        vertices = [compare(x) for x in rv]
        components = [compare(y)[1] for y in qv]
        for old, new in target:
            assert 0 <= new <= old <= new + F(1, 2)
            if old >= 1:
                assert all(new + d >= F(1, 2) for d in components)
                losses += len(components)
        for t, h in columns:
            weighted = scale * sum(vertices[k][0] for k in t) / 3
            if weighted > 1:
                continue
            assert vertices[h][1] == components[h] == 0
            boundary += int(weighted == 1 and vertices[h][0] > 0)
            for old, new in target:
                if old == 0:
                    assert new + components[h] == 0
                    hits += 1
    assert min(hits, losses, boundary) > 0
    return hits, losses, boundary


if __name__ == "__main__":
    for size in (2, 17, 10**10):
        print(size, "hits, losses, threshold equalities", verify(size))
