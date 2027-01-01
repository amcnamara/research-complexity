"""Exact small subfamily for chains.md. Uses only the Python standard library."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import prod

# Six of the masks for r=3, each with the same filler.
n = 6
indices = range(n)
labels = [frozenset(p) for p in combinations(range(1, 5), 2)]
masks = [p | {0} for p in labels]
points = list(combinations(indices, 2))


def law(pair):
    return tuple(F(int(i in pair), 2) for i in indices)


def readings(weights):
    """The physical y_t and pair conventions give 0, -1, or 2 lambda_i - 1."""
    assert sum(weights) == 1 and min(weights) >= 0
    losses = [sum(w * int(pair <= mask) for mask, w in zip(masks, weights))
              for pair in labels]
    assert tuple(losses) == weights
    old = (0, -1) + tuple(2 * x - 1 for x in losses)
    values = {k: val for j, val in enumerate(old) for k in ((j, 0), (j, 1))}
    best = max(values.values())
    assert best == values[0, 0] == values[0, 1] == 0
    assert all(best > values[1, i] for i in (0, 1))
    # First n columns are pair words at zero. Others are zero words at q_i.
    return (*losses, *(best - values[j + 2, 0] for j in indices))


def incidence():
    table = {p: readings(law(p)) for p in points}
    facets = [frozenset(p for p in points if table[p][j] == 0) for j in range(2 * n)]
    top = frozenset(points)
    faces = {top}
    for h in facets:
        faces |= {f & h for f in faces}
    assert frozenset() in faces
    assert all(sum(p in h for h in facets) == n for p in top)  # nonsimple
    assert all(len(h) in (5, 10) for h in facets)
    # A face is the intersection of the facets containing it.
    def covers(f):
        larger = [g for g in faces if f < g]
        return [g for g in larger if not any(h < g for h in larger)]

    @cache
    def paths(f):
        if f == top:
            return [(top,)]
        return [(f,) + path for g in covers(f) for path in paths(g)]

    flags = paths(frozenset())
    profiles = {tuple(sum(f <= h for f in path[1:]) for h in facets) for path in flags}
    assert all(len(path) == n + 1 for path in flags)
    assert len(flags) == len(profiles) <= (n + 1) ** len(facets)
    # Compute the VC dimension directly, with no generator hypothesis.
    b = max(k for k in range(1, n + 1) if
            any(len({f.intersection(chosen) for f in faces}) == 2 ** k
                for chosen in combinations(points, k)))
    assert b == 5 and 2 ** (n * (n + 1) // 2) <= (2 ** n * len(flags)) ** b
    print("Faces, flags, distinct profiles, shattering", len(faces), len(flags), len(profiles), b)
    return table


def menus(table):
    row = [(0, 1), (0, 2), (0, 3), (4, 5)]
    col = [1, 2, 3, n]  # three coordinate words and a comparison at q_0
    diag = [table[p][j] for p, j in zip(row, col)]
    assert diag == [F(1, 2)] * 3 + [1]
    for i, p in enumerate(row):
        for j, k in enumerate(col):
            assert table[p][k] == (diag[i] if i == j else 0)

    def mix(z):
        w = [F(x) / d for x, d in zip(z, diag)]
        total = sum(w)
        actual = tuple(sum(m * law(p)[i] for m, p in zip(w, row)) / total for i in indices)
        values = readings(actual)
        scaled = [values[j] * total for j in col]
        assert scaled == list(z)
        return tuple(values[j] for j in col)

    for z in product(range(3), repeat=4):
        if any(z):
            mix(z)
    rows = [mix([int(a & b == 0) for b in range(4)]) for a in range(4)]
    for a, b in product(range(64), repeat=2):
        tests = [rows[(a >> s) & 3][(b >> s) & 3] for s in (0, 2, 4)]
        assert (prod(tests) > 0) == (a & b == 0)
        if (a & b).bit_count() == 1:
            assert tests.count(0) == 1
    print("Nonzero ternary menus, block pairs", 3 ** 4 - 1, 64 ** 2)


if __name__ == "__main__":
    menus(incidence())
