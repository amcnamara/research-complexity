"""Finite sign and projection checks for the supervisor's two-band layout."""

from collections import Counter


def orientation(a, b, c):
    if a == b or b == c or a == c:
        return 0
    return 1 if (b - a) % 3 == 1 else -1


def cell(sw, se, nw, ne):
    return orientation(sw, se, ne), orientation(sw, ne, nw)


def check(scale):
    h = 2 * scale + 2
    r = h + 3
    width = 72 << r
    west, east = 64 << r, 80 << r
    assert 1 < west - 1 < width - 2
    assert width + 1 < east - 1 < 2 * width - 1
    assert 5 << h < width // 2 < (64 << r) < width - 1
    assert scale + 1 < h - 3
    assert cell(0, 1, 2, 2) == (1, 0)
    # The x projection is x >> r. Each of these forward ranks occurs once.
    for edge in (west, east):
        assert (edge >> r) == ((edge - 1) >> r) + 1

    def project(y):
        return ((y >> (h - 3)) << 4) | (((y >> scale) & 3) << 2) | (y & 3)

    def interior(y):
        band = y >> h
        if band == 2:
            return (1, 0, 2, 2)[(y >> scale) & 3]
        if band == 4 and (y >> (h - 3)) & 7 == 0:
            return (0, 1, 2, 2)[y & 3]
        return 2

    all_right = Counter()
    retained_right = Counter()
    seen = set()
    first = project(1)
    last = project((64 << r) - 1)
    # The rest of the vertical sector is blank. Only the two fringes
    # can have three colours in a cell above the exceptional bottom edge.
    for y in range(1, 5 << h):
        u, v = project(y), project(y + 1)
        assert v <= u + 1
        take = v == u + 1 and first <= u < last and u not in seen
        if take:
            seen.add(u)
        a, b = interior(y), interior(y + 1)
        if a == b or 2 in (a, b):
            continue
        left = cell(2, a, 2, b)
        right = cell(a, 2, b, 2)
        assert left[1] == right[0] == 0
        assert left[0] == -right[1] and right[1] != 0
        all_right[right[1]] += 1
        if take:
            retained_right[right[1]] += 1

    assert all_right == {1: 1 << scale, -1: 1 << (2 * scale - 3)}
    assert retained_right == {1: 8, -1: 4}
    charge = all_right[1] - all_right[-1]
    trimmed = retained_right[1] - retained_right[-1]
    assert charge < 0 < trimmed
    print(scale, charge, trimmed, 1 + 2 * sum(all_right.values()))


if __name__ == "__main__":
    for exponent in (6, 7, 8):
        check(exponent)
