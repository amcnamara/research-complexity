"""Exact certificates for the two crossing directions in the fixed three-dimensional example."""
from fractions import Fraction as F
from itertools import product


# Every row means a x + b y + c z <= h. Use only the ten displayed facets.
ROWS = {
    "x0": (-1, 0, 0, 0), "x1": (1, 0, 0, 1),
    "left": (0, -1, 0, 1), "right": (0, 1, 0, 1),
    "low0": (-1, 0, -1, 0), "low1": (1, 0, -1, 1),
    "high0": (-1, 0, 1, 1), "high1": (1, 0, 1, 2),
    "bevel-": (0, -1, 1, F(7, 4)), "bevel+": (0, 1, 1, F(7, 4)),
}
FACET_POINTS = {
    "x0": (0, 0, F(1, 2)), "x1": (1, 0, F(1, 2)),
    "left": (F(1, 2), -1, 0), "right": (F(1, 2), 1, 0),
    "low0": (F(1, 4), 0, -F(1, 4)), "low1": (F(3, 4), 0, -F(1, 4)),
    "high0": (F(1, 4), 0, F(5, 4)), "high1": (F(3, 4), 0, F(5, 4)),
    "bevel-": (F(1, 2), -F(3, 4), 1), "bevel+": (F(1, 2), F(3, 4), 1),
}
CENTER = F(1, 2)
SIDES = {"left", "right"}


def tight(point, scale=1):
    x, y, z = point
    slack = {row: scale * h - a*x - b*y - c*z for row, (a, b, c, h) in ROWS.items()}
    assert all(v >= 0 for v in slack.values())
    return {row for row, v in slack.items() if v == 0}


def check_incompatible_pairs():
    # Positive combinations of original inequalities give the contradictions.
    # A marked row is used with reversed sign, since equality is required.
    for i in ("0", "1"):
        for side, bevel in (("left", "bevel-"), ("right", "bevel+")):
            bad = [
                [("left", -1), ("right", -1)],
                [("low"+i, -1), ("high"+i, -1), ("x"+i, 2)],
                [(side, -1), ("high"+i, -1), (bevel, 1), ("x"+i, 1)],
            ]
            for combination in bad:
                total = [sum(c * ROWS[r][j] for r, c in combination) for j in range(4)]
                assert total[:3] == [0, 0, 0] and total[3] < 0


def components(sets):
    # The nerve is covered by the indicated maximal simplices.
    blocks = []
    for simplex in sets:
        if not simplex:
            continue
        new = set(simplex)
        for block in blocks[:]:
            if not block.isdisjoint(new):
                new |= block
                blocks.remove(block)
        blocks.append(new)
    return blocks


def boundary(i, mask_index, t):
    # t = 1/2 is common to all diameters. At the small end window, i is forced
    # as the nearer end of the negative factor. The inequalities across the
    # entire window that exclude the far top and bottom are proved in maps.md.
    low, high = "low"+str(mask_index), "high"+str(mask_index)
    mask = SIDES | {low, high}
    witnesses = [(i, -1, 0), (i, 1, 0), (i, 0, 1)]
    simplices = []
    for x, y, z in witnesses:
        tight((x+t, y, z), scale=2)
        simplices.append(tight((x, y, z)) & mask)
    if i == mask_index:
        assert simplices == [{"left", low}, {"right", low}, {high}]
    else:
        assert simplices == [{"left"}, {"right"}, set()]
        assert t > F(3, 2) if i == 0 else t < -F(1, 2)
    return components(simplices)


def map_entry(i, j):
    full = boundary(j, j, CENTER)
    window = (F(7, 4), F(15, 8)) if i == 0 else (-F(3, 4), -F(7, 8))
    small = boundary(i, j, window[0])
    assert small == boundary(i, j, window[1])
    assert len(full) == len(small) == 2
    # Pull back the indicator of one component modulo constant functions.
    image = []
    for part in small:
        containing = [k for k, dest in enumerate(full) if part <= dest]
        assert len(containing) == 1
        image.append(containing[0])
    return int(image[0] != image[1])


def main():
    assert tight((CENTER, 0, F(1, 2))) == set()
    assert set(FACET_POINTS) == set(ROWS)
    for row, point in FACET_POINTS.items():
        assert tight(point) == {row}
    check_incompatible_pairs()
    table = [[map_entry(i, j) for j in range(2)] for i in range(2)]
    assert table == [[1, 0], [0, 1]]
    print("genuine facets", len(ROWS), "rank table", table)
    # This checks the scalar tensor rule on finite tables, conditional on Kunneth.
    for k in range(1, 7):
        words = list(product(range(2), repeat=k))
        for a, b in product(words, repeat=2):
            entry = 1
            for x, y in zip(a, b):
                entry *= table[x][y]
            assert entry == int(a == b)
        print("products", k, "total rows", 20*k, "identity order", len(words))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without optimization.")
    main()
