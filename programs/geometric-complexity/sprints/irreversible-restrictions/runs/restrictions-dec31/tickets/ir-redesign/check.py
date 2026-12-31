"""Exact finite controls for the three-input identity. No asymptotic inference."""

from fractions import Fraction as Q
from itertools import product
from math import prod

GAINS = (2, 3, 5, 7, 11)
TILTS = (2, 7, 3, 19, 5)
LENGTH = len(GAINS)
FREE = (None,) * (LENGTH + 2)


def choose(left, right, mask):
    return max(left, right) if mask is None else (left, right)[mask]


def read(a, b, c, masks=FREE, gains=GAINS, tilts=TILTS, s=Q(11, 7)):
    e = choose(a, c, masks[0])
    y = e - a
    x = b - a
    path = []
    for t, d, slot in zip(gains, tilts, masks[1:-1], strict=True):
        x = choose(x - (t - 1) * d * y, t * x, slot)
        path.append(x)
    h = a + Q(x - (b - a), prod(gains) - 1)
    return choose(h, c + s * (c - e), masks[-1]), path


def pruning():
    grid = list(product(range(-2, 3), repeat=3))
    survivors = [
        mask
        for mask in product((None, 0, 1), repeat=LENGTH + 2)
        if all(read(*w, masks=mask)[0] == max(w) for w in grid)
    ]
    assert survivors == [FREE], survivors
    print("grid, simultaneous masks, exact on grid:", len(grid), 3 ** len(FREE), len(survivors))


def specialize():
    # Freeze each formal word. At the specialized numbers it may be infeasible.
    triples = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    tested = 0
    for mask in product((0, 1), repeat=len(FREE)):
        for j in range(LENGTH):
            gains = tuple(1 + int(i == j) for i in range(LENGTH))
            for s in (0, -1):
                tilts = (s,) * LENGTH
                for a, b, c in triples:
                    e = (a, c)[mask[0]]
                    expected = (a if s == 0 else e, b)[mask[1 + j]]
                    if mask[-1]:
                        expected = c if s == 0 else e
                    assert read(a, b, c, mask, gains, tilts, s)[0] == expected
                    tested += 1
    print("formal slot specializations:", tested)


def rank(rows):
    basis = {}
    for row in rows:
        row = list(map(Q, row))
        for j, val in enumerate(row):
            if not val:
                continue
            if j not in basis:
                basis[j] = [x / val for x in row]
                break
            row = [x - val * y for x, y in zip(row, basis[j], strict=True)]
    return len(basis)


def walls():
    # A=0, C=1, B<0. Invert the preceding increasing stages at each switch.
    knots = []
    for j in range(LENGTH):
        b = Q(-TILTS[j])
        for i in reversed(range(j)):
            t, d = GAINS[i], TILTS[i]
            b = min(b / t, b + (t - 1) * d)
        assert b < 0
        knots.append(b)
    assert len(set(knots)) == LENGTH
    rows = []
    for b in [min(knots) - 1, *sorted(knots), max(knots) / 2]:
        out, path = read(0, b, 1)
        assert out == 1
        rows.append([1, b, *path])
    assert rank(rows) == LENGTH + 2
    print("distinct walls, rank including two affine readings:", len(knots), rank(rows))


if __name__ == "__main__":
    pruning()
    specialize()
    walls()
