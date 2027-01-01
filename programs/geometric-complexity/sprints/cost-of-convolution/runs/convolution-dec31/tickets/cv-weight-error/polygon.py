"""Exact angle, sign and block checks for the priced polygon controls."""

from itertools import product


def error_numerator(normals, d, m):
    # The full turn has length 8m. A nonpositive dot product selects
    # the closed interval from a quarter turn to three quarters.
    hit = sum(d is None or 2*m <= (d - u) % (8*m) <= 6*m for u in normals)
    return 2*hit - len(normals)


def signs(m, edges):
    normals = tuple(8*i+4 for i in edges)
    cuts = sorted({(u + sign*2*m) % (8*m) for u in normals for sign in (-1, 1)})
    after = cuts[1:] + [cuts[0] + 8*m]
    # One point in each open sector, and every boundary ray.
    for x, y in zip(cuts, after):
        assert y - x >= 2
        on = error_numerator(normals, x, m)
        off = error_numerator(normals, x+1, m)
        if len(normals) % 2:
            assert abs(on) == abs(off) == 1
        else:
            assert on == 2 and off == 0
    # At zero all closed halfspaces include the point.
    assert error_numerator(normals, None, m) == len(normals)
    return 2*len(cuts)


def height(m):
    normals = tuple(8*i+4 for i in range(m))
    # The right semicircle parametrizes the line d_1 = 1.
    cuts = sorted({(u + sign*2*m + 4*m) % (8*m) - 4*m
                   for u in normals for sign in (-1, 1)})
    internal = [x for x in cuts if -2*m < x < 2*m]
    assert len(internal) == m-1
    points = [-2*m+1, *internal, 2*m-1]
    assert all(y > x+1 for x, y in zip(points, points[1:]))
    integral = sum(error_numerator(normals, x, m) for x in points)
    integral -= sum(error_numerator(normals, x+1, m) for x in points[:-1])
    assert integral == m
    return len(internal)


def blocks(q, t):
    m = 1 << q
    length = 1 << (q-t)
    # The middle edge of the first block maps by endpoint equalities.
    selected = set()
    for word in product((0, 1), repeat=t):
        a, b = length//2-1, length//2
        for j, reflect in enumerate(word, q-t):
            if reflect:
                a, b = (2 << j) - 1 - b, (2 << j) - 1 - a
            assert b == a+1 and 0 <= a < b < (2 << j)
        selected.add(a)
    assert selected == {j*length + length//2-1 for j in range(1 << t)}
    return len(selected), signs(m, selected)


def main():
    rays = cuts = 0
    for m in range(3, 102, 2):
        rays += signs(m, range(m))
        cuts += height(m)
    print("odd polygon sign cases and height cuts", rays, cuts)
    pairs = [blocks(q, t) for q in range(4, 12) for t in range(2, q-1)]
    print("layouts, marked words, even sign cases", len(pairs),
          sum(x for x, _ in pairs), sum(y for _, y in pairs))
    for x in range(-4, 7):
        exact = int(0 <= x <= 4) + int(-2 <= x <= 2) - int(-2 <= x <= 4)
        assert exact == int(0 <= x <= 2)
    print("interval tests", 11)


if __name__ == "__main__":
    main()
