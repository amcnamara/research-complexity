"""Independent checks of the sign, box promises, and fixed supplied address."""
from collections import Counter
from itertools import product

# Map the three colours to a positively oriented triangle. Use an
# area determinant for faces and directed transitions for box edges.
xy = ((1, 0), (0, 1), (0, 0))


def area(a, b, c):
    u, v = xy[a]
    x, y = xy[b]
    s, t = xy[c]
    return (x-u)*(t-v) - (y-v)*(s-u)


def chain(word):
    return sum((a == 0 and b == 1) - (a == 1 and b == 0)
               for a, b in zip(word, word[1:]))


def measure(side, t, interior):
    w = side*t
    bottom = bytearray([2]) * (2*w+1)
    bottom[w-1:w+1] = bytes([0, 1])
    grid = [bottom] + [interior(j) for j in range(1, w)]
    grid.append(bytearray([2]) * (2*w+1))
    faces = {}
    totals = {}
    for i, j in product(range(2*t), range(t)):
        l, r = side*i, side*(i+1)
        b, u = side*j, side*(j+1)
        flux = (chain(grid[b][l:r+1]) - chain(grid[u][l:r+1])
                + chain([row[r] for row in grid[b:u+1]])
                - chain([row[l] for row in grid[b:u+1]]))
        total = 0
        for y in range(b, u):
            lo, hi = grid[y:y+2]
            assert len(lo) == len(hi) == 2*w+1
            assert lo[0] == lo[-1] == hi[0] == hi[-1] == 2
            for x in range(l, r):
                a, c = lo[x], hi[x+1]
                if a == c:  # Both triangles share this diagonal.
                    continue
                lower, upper = area(a, lo[x+1], c), area(a, c, hi[x])
                if lower:
                    faces[x, y, 0] = lower
                if upper:
                    faces[x, y, 1] = upper
                total += lower + upper
        assert flux == total
        totals[i, j] = total
    right = sum(v for (i, _), v in totals.items() if i >= t)
    assert sum(totals.values()) == 1
    seam = [row[w] for row in reversed(grid)]
    assert chain(seam) == right
    occupied = {(x//side, y//side) for x, y, _ in faces}
    charged = {b: v for b, v in totals.items() if v}
    return faces, occupied, charged, right


def promise(t, radius, occupied, charged):
    for half in (False, True):
        signs = {v > 0 for (x, _), v in charged.items() if (x >= t) == half}
        if len(signs) > 1:
            return False
    return all(any((x >= t) == (a >= t) and max(abs(x-a), abs(y-b)) <= radius
                   for a, b in charged) for x, y in occupied)


def samples(values, t=2, raw=False):
    m = len(values)
    side, w = 36*m, t*36*m
    assert m > 0 and m & (m-1) == 0
    # Evaluate the coordinate specification with a deliberately
    # nonzero sign wire on inactive words. Raw drops tripling and bias.
    def row(y):
        line = bytearray([2]) * (2*w+1)
        i = y >> 2
        v = values[i & (m-1)]
        count = m if raw else 3*m
        enabled = (i < count and v != 0) or (i == count and not raw)
        high = not (y & 2 and enabled)
        low = (i < count and v >= 0) ^ (y & 1)
        line[w] = 2 if high else low
        return line

    faces, occupied, charged, d = measure(side, t, row)
    anchor = (w-1, 0, 0)
    assert faces.pop(anchor) == 1
    decoded = []
    for i in range(m if raw else 3*m+1):
        y = 4*i+2
        v = faces.pop((w, y, 1), 0)
        assert faces.pop((w-1, y, 0), 0) == -v
        decoded.append(v)
    assert not faces
    assert tuple(decoded) == (values if raw else values*3 + (-1,))
    assert occupied == {(t-1, 0), (t, 0)}
    legal = promise(t, 0, occupied, charged)
    if raw:
        assert d in (0, 1) and not legal
    else:
        assert legal and d == 3*sum(values)-1
        assert charged == {(t-1, 0): 1-d, (t, 0): d}
        assert (d > 0) == (sum(values) > 0)
    return anchor, d


def boundary_controls():
    # A change immediately above the exceptional bottom edge can
    # move the sole full face to the opposite half on a general board.
    w = 72
    for label in (0, 2):
        def row(y):
            line = bytearray([2]) * (2*w+1)
            if y == 1:
                line[w] = label
            return line
        faces, occupied, charged, d = measure(36, 2, row)
        expected = (w, 0, 1) if label == 0 else (w-1, 0, 0)
        assert faces == {expected: 1} and d == int(label == 0)
        assert promise(2, 0, occupied, charged)

    # Arbitrary interiors, with no promise enforced. Exercise raw 11,
    # both ends of the seam and faces across every box boundary.
    for offset in range(8):
        def row(y):
            line = bytearray([2]) * (2*w+1)
            for x in range(1, 2*w):
                code = ((x*x + 3*y + x*y + offset) >> (offset % 3)) & 3
                line[x] = min(2, code)
            return line
        measure(36, 2, row)


def large_indices():
    # Check extreme coordinates without allocating the board.
    cases = 0
    for n, t in product((0, 1, 2, 7, 31, 64, 255, 512, 2000), (2, 3)):
        m = 1 << n
        side, w = 36*m, 36*m*t
        q = w.bit_length()
        assert q == n + (36*t).bit_length() and (2*w).bit_length() == q+1
        assert (3*m+1).bit_length() <= q-2
        assert 12*m+5 < side
        for i in (0, m-1, m, 2*m-1, 2*m, 3*m-1, 3*m, 3*m+1):
            for j in range(4):
                y = 4*i+j
                assert y < side
                assert (y >> 2) & (m-1) == i % m
                assert bool((y & 2) and (y >> 2) < 3*m+1) == (j >= 2 and i <= 3*m)
                cases += 1
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    for a, b, c in product(range(3), repeat=3):
        assert area(a, b, c) == chain([a, b, c, a])
    boundary_controls()
    samples((1, -1), raw=True)
    samples((1,), raw=True)
    print("27 local signs, 10 boundary controls, 2 failed unshifted promises,",
          large_indices(), "coordinate checks")
    for n, t in ((0, 2), (1, 2), (2, 2), (0, 3)):
        anchors, counts = set(), Counter()
        for values in product((-1, 0, 1), repeat=1 << n):
            anchor, d = samples(values, t)
            anchors.add(anchor)
            counts[d] += 1
        assert len(anchors) == 1
        print("width", n, "t", t, "fixed face", anchors.pop(),
              "boards", sum(counts.values()), "right sums", sorted(counts.items()))
