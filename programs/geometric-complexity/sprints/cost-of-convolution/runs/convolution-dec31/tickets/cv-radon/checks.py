"""Finite adverse checks for supplied intervals and local face certificates."""

from itertools import permutations, product


def intervals():
    # The compactly supported mass of a closed interval with its two boundary
    # labels removed is computed by inclusion-exclusion on the labels.
    grid = range(-2, 3)
    data = [(x, y) for x, y in product(grid, repeat=2) if x <= y]
    cases = [0, 0, 0]
    for (a, b), (c, d), t in product(data, data, range(-5, 6)):
        lo, hi = a - c, b - d
        closed = int(a - t <= d and c <= b - t)
        if c == d:
            value = closed
        else:
            value = int(a - t <= c <= b - t) + int(a - t <= d <= b - t) - closed
        expected = int(lo <= t <= hi) - int(hi < t < lo)
        mirror = int(-hi <= -t <= -lo) - int(-lo < -t < -hi)
        assert value == expected == mirror
        cases[0 if lo < hi else 1 if lo == hi else 2] += 1
    return tuple(cases)


def triple_corners():
    # For three preassigned codes and one further bit, test all affine
    # restrictions at the missing corner using the square identity.
    square = tuple(product((0, 1), repeat=2))
    count = 0
    for a, b, c, spare in permutations(square):
        for x, y, z in product((0, 1), repeat=3):
            for bit in (0, 1):
                vals = {a: -int(bit != x), b: -int(bit != y), c: int(bit != z)}
                diag = tuple(1 - i for i in spare)
                vals[spare] = sum(vals.values()) - 2 * vals[diag]
                assert vals[0, 0] + vals[1, 1] == vals[1, 0] + vals[0, 1]
                assert abs(vals[spare]) <= 3
                count += 1
    return count


def selector():
    # Check the prescribed contact and gap by the last bit and the number
    # of other ones. There are no unknown prices or maximizers in the test.
    count = 0
    for n in range(2, 65):
        for s, k in product((0, 1), range(n)):
            value = -s * (1 + k)
            assert -n <= value <= 0
            assert (value == 0) == (s == 0)
            assert (value == -n) == (s == 1 and k == n - 1)
            count += 1
    return count


def signs():
    # Square plus a triangle versus its reflection. Entries are the supplied
    # supports of the square, the triangle and its reflection in that order.
    rows = {(1, 0): (1, 1, 0), (0, 1): (1, 1, 0), (1, 1): (2, 1, 0),
            (-1, 0): (1, 0, 1), (0, -1): (1, 0, 1), (-1, -1): (2, 0, 1)}
    f = {u: s + a - b for u, (s, a, b) in rows.items()}
    for (i, j), (s, a, b) in rows.items():
        assert rows[-i, -j] == (s, b, a)
        assert f[i, j] + f[-i, -j] == 2 * s
    assert f[-1, -1] > f[-1, 0] + f[0, -1]
    return len(rows)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    print("closed, singleton, reversed interval samples", intervals())
    print("three-corner checks", triple_corners())
    print("selector checks", selector())
    print("square and triangle checks", signs())
