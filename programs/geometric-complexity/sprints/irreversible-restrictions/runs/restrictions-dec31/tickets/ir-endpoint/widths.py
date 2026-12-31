"""Exact endpoint and split costs for the C_2 example of triangular.md."""

from fractions import Fraction as F
from itertools import product

from checks import dot, sub, support

BITS = list(product((0, 1), repeat=3))
COEFF = ((0, 0, 1), (0, 0, -1), (0, 0, 0))
OFFSETS = ((1, 3, 1), (1, 4, 2))


def build(optimized):
    b = [list(row) for row in OFFSETS]
    p = [[[0]*3 for _ in BITS] for _ in b]
    widths = [[[0]*3 for _ in BITS] for _ in b]
    for i in reversed(range(3)):
        d = b[1][i] - b[0][i]
        f = [[side*d + dot(COEFF[i], x) for x in bank] for side, bank in enumerate(p)]
        if optimized:
            b[0][i] = -min(map(min, f))
            b[1][i] = b[0][i] + d
        for side, bank in enumerate(p):
            for j, x in enumerate(bank):
                u = b[0][i] + f[side][j]
                assert u >= int(not optimized)
                widths[side][j][i] = u
                x[i] = BITS[j][i]*u
    points = [[(x+y, side-z, y) for x, y, z in bank] for side, bank in enumerate(p)]
    slacks = [[tuple(val for t, u in zip(x, widths[side][j], strict=True)
                     for val in (t, u-t)) for j, x in enumerate(bank)]
              for side, bank in enumerate(p)]
    return b, points, slacks


def check():
    old, new = build(False), build(True)
    assert new[0] == [[0, 0, 0], [0, 1, 1]]
    old_cols = [sub(x, y) for y, x in zip(*old[1], strict=True)]
    assert old_cols == [sub(x, y) for y, x in zip(*new[1], strict=True)]
    assert set(old_cols) == {(x, y, x*y) for x, y in product((0, 1), repeat=2)}
    for bank in old[1]:
        assert len(set(bank)) == len(BITS)

    repairs = zeros = 0
    for side in range(2):
        rows = [zip(*model[2][side], strict=True) for model in (old, new)]
        for s, t in zip(*rows, strict=True):
            assert all(a or not b for a, b in zip(s, t, strict=True))
            factors = {F(b, a) for a, b in zip(s, t, strict=True) if a}
            assert factors
            if factors == {0}:
                zeros += 1
            elif len(factors) > 1:
                repairs += 1
                scale = max(factors)
                for a, b in zip(s, t, strict=True):
                    first = b/scale
                    second = a-first
                    assert min(first, second) >= 0
                    assert scale * first + 0 * second == b
    assert zeros == 6

    facets = set()
    prices = set(product(range(-2, 3), repeat=3))
    for i, sign in product(range(3), (-1, 1)):
        a, b, c = (sign*int(j == i) for j in range(3))
        facets.add((a, max(a, 0)-max(b, 0)-c, b-a))
    assert facets <= prices and len(facets) == 6
    # The old projection is invertible. Each facet price acts on one slot.
    hits = set()
    ties = 0
    for w in prices:
        x, y, z = w
        gaps = (x, x+z, max(x, 0)-y-max(x+z, 0))
        ties += int(0 in gaps)
        mu = tuple(h for u in gaps for h in (max(-u, 0), max(u, 0)))
        if w in facets:
            assert sum(mu) == 1
            hits.add(mu.index(1))
        for b, images, slacks in (old, new):
            values = [support(bank, w) for bank in images]
            assert values[1] - values[0] == max(0, x, y, x+y+z)
            for side in range(2):
                assert values[side] == side*y + dot(mu[1::2], b[side])
                for v, s in zip(images[side], slacks[side], strict=True):
                    assert dot(mu, s) == values[side] - dot(w, v)
    assert len(hits) == 6
    print(f"8 columns, {len(facets)} facets, {len(prices)} prices, {ties} with ties")
    print(f"12 initial, {repairs} added, {repairs + zeros} removed, {12 - zeros} final")


if __name__ == "__main__":
    check()
