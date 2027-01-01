"""Exact finite stress tests for the price laws. Run with python3 -B adverse.py."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def nonempty_subsets(items):
    for size in range(1, len(items) + 1):
        yield from combinations(items, size)


def rectangles(support, row, col):
    """Group entries by their two flattening labels, allowing arbitrary subsets."""
    pairs = {(row(e), col(e)): e for e in support}
    assert len(pairs) == len(support)
    for rows in nonempty_subsets(sorted({row(e) for e in support})):
        for cols in nonempty_subsets(sorted({col(e) for e in support})):
            if all(k in pairs for k in product(rows, cols)):
                yield frozenset(pairs[k] for k in product(rows, cols))


def dot(d, r):
    return sum(d[e] * r[e] for e in d)


def elbow():
    corner, right, bottom = (0, 0), (0, 1), (1, 0)
    support = (corner, right, bottom)
    single = set(rectangles(support, lambda e: e[0], lambda e: e[1]))
    square = list(product(support, repeat=2))
    joint = list(rectangles(square, lambda ef: (ef[0][0], ef[1][0]),
                            lambda ef: (ef[0][1], ef[1][1])))
    strict = 0
    for rect in joint:
        left, other = (frozenset(ef[i] for ef in rect) for i in (0, 1))
        assert left in single and other in single
        box = set(product(left, other))
        assert rect <= box
        strict += rect != box
    assert strict > 0

    certificates = []
    for a in range(5):
        for b in range(5 - a):
            p = {corner: Q(4 - a - b, 4), right: Q(a, 4), bottom: Q(b, 4)}
            # Mix the horizontal and vertical maximal rectangles.
            t = Q(a, a + b) if a + b else Q(1, 2)
            r = {corner: 1, right: t, bottom: 1 - t}
            d = {e: p[e] / r[e] if p[e] else 0 for e in support}
            assert dot(d, r) == 1
            assert max(sum(d[e] for e in rect) for rect in single) == 1
            certificates.append((p, r, d))

    for (p, r, d), (q, s, g) in product(certificates, repeat=2):
        dual = {(e, f): d[e] * g[f] for e, f in square}
        primal = {(e, f): r[e] * s[f] for e, f in square}
        assert all(dual[e, f] * primal[e, f] == p[e] * q[f] for e, f in square)
        assert dot(dual, primal) == 1
        assert max(sum(dual[k] for k in rect) for rect in joint) == 1
    print(f"L: {len(single)} rectangles, {len(joint)} on square, "
          f"{strict} strict subsets of projection products, {len(certificates)**2} law pairs")


def merges():
    x = {(0, 0, 0): 2, (1, 0, 0): 3, (0, 1, 0): 5, (0, 0, 1): 7}
    maps = (((1, 2), (0, 1)), ((2, 3), (1, 0)), ((1, 0), (0, 1)))
    matrix = {y: {e: prod(m[i][j] for m, i, j in zip(maps, y, e)) for e in x}
              for y in product(range(2), repeat=3)}
    out = {y: dot(row, x) for y, row in matrix.items() if dot(row, x)}
    assert len(out) < len(matrix) and max(out.values()) > max(x.values())
    kernel = {y: {e: Q(matrix[y][e] * x[e], out[y]) for e in x} for y in out}
    q = {y: Q(1, len(out)) for y in out}
    p = {e: sum(q[y] * kernel[y][e] for y in out) for e in x}
    assert sum(p.values()) == 1
    for cut in range(3):
        def row(e):
            return e[cut]

        def col(e):
            return e[:cut] + e[cut + 1:]

        images = set(rectangles(out, row, col))
        atoms = list(rectangles(x, row, col))
        strict = 0
        for rect in atoms:
            image = frozenset(y for y in out if any(matrix[y][e] for e in rect))
            assert image in images
            # Constant numerical atom on this rectangle, dominated by x.
            value = min(x[e] for e in rect)
            atom = {e: value if e in rect else 0 for e in x}
            ratio = {e: Q(atom[e], x[e]) for e in x}
            pushed = {y: Q(dot(matrix[y], atom), out[y]) for y in out}
            assert dot(q, pushed) == dot(p, ratio)
            for y in out:
                assert pushed[y] == dot(kernel[y], ratio)
                mass = sum(kernel[y][e] for e in rect)
                assert mass <= int(y in image)
                strict += mass < int(y in image)
        assert strict > 0
        print(f"Merge cut {cut}: {len(atoms)} atoms, {strict} strict support inequalities")


if __name__ == "__main__":
    elbow()
    merges()
