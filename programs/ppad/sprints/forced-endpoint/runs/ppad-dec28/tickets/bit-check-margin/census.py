"""Finite checks of the statement on synthetic small rectangles.

Compute signs from the determinant of the positions of 0, 1 and 2.
Retain the cell and face index of every full triangle before comparing totals.
"""

from collections import Counter
from itertools import product


def determinant(tri, labels):
    if len(set(labels)) != 3:
        return 0
    (x, y), (u, v), (a, b) = [tri[labels.index(i)] for i in range(3)]
    return (u-x)*(b-y) - (v-y)*(a-x)


def census(w, h, data, flip):
    """Inspect all fixed-width coin strings, including invalid cells."""
    p, q = (2*w).bit_length(), h.bit_length()
    full = {}
    valid = 0

    def colour(pos):
        x, y = pos
        if x in (0, 2*w) or y in (0, h):
            if y == 0 and x in (w-1, w):
                return x-(w-1)
            return 2
        return min(2, data.get(pos, 3))

    for code in range(1 << (p+q+1)):
        x = (code >> 1) % (1 << p)
        y = code >> (p+1)
        which = code % 2
        if x >= 2*w or y >= h:
            continue
        valid += 1
        sw, se, ne, nw = (x, y), (x+1, y), (x+1, y+1), (x, y+1)
        if flip and (x, y) == (w+2, 2):
            tri = ((sw, se, nw), (se, ne, nw))[which]
        else:
            tri = ((sw, se, ne), (sw, ne, nw))[which]
        det = determinant(tri, tuple(map(colour, tri)))
        if det:
            assert abs(det) == 1
            right = sum(u for u, _ in tri) > 3*w
            vote = int(right == (det > 0))
            assert (x, y, which) not in full
            full[x, y, which] = vote, det

    assert valid == 4*w*h
    assert sum(det for _, det in full.values()) == 1
    raw = Counter(v for v, _ in full.values())
    big, small = max(raw[0], raw[1]), min(raw[0], raw[1])
    assert big > small and big+small == len(full)
    repeats = (big + small - 1)//(big - small) + 1
    assert big**repeats >= 3 * small**repeats
    return full


def separated():
    # Compress blank space to stress the minimum separation of each feature.
    boards = faces = 0
    for w in (4, 5):
        for length in range(1, 5):
            h = 4*length + 2
            for row in product((None, 0, 1), repeat=length):
                data = {(w+2, 2): 0, (w+3, 3): 1}
                expected = {(w-1, 0, 0): (0, 1)}
                for i, z in enumerate(row):
                    if z is None:
                        continue
                    y = 4*i+2
                    data[w, y], data[w, y+1] = z, 1-z
                    expected[w-1, y, 0] = z, 1-2*z
                    expected[w, y, 1] = z, 2*z-1
                for flip in (True, False):
                    if not flip:
                        expected[w+2, 2, 0] = 0, -1
                        expected[w+2, 2, 1] = 1, 1
                    full = census(w, h, data, flip)
                    assert full == expected
                    counts = Counter(v for v, _ in full.values())
                    assert counts[0] == 2*row.count(0)+2-flip
                    assert counts[1] == 2*row.count(1)+1-flip
                    boards += 1
                    faces += len(full)
    print("Separated boards, full addresses", boards, faces)


def varied_cell():
    # Exhaust the two-bit labeller outputs at the optional diagonal.
    # Other vertices deliberately allow faces not in the separated family.
    w, h = 5, 7
    corners = ((7, 2), (8, 2), (8, 3), (7, 3))
    changed = 0
    for values in product(range(4), repeat=4):
        data = dict(zip(corners, values))
        data.update({(4, 0): 3, (5, 0): 0, (5, 1): 0, (6, 2): 1,
                     (6, 3): 0, (5, 5): 0, (5, 6): 1, (5, 7): 1})
        a, b = (census(w, h, data, flip) for flip in (False, True))
        assert {k: v for k, v in a.items() if k[:2] != corners[0]} == {
            k: v for k, v in b.items() if k[:2] != corners[0]}
        signed = lambda full: sum(2*v-1 for v, _ in full.values())
        assert signed(a) == signed(b)
        assert abs(len(a) - len(b)) in (0, 2)
        changed += len(a) != len(b)
    assert changed
    print("Diagonal comparisons, changes in raw population", 4**4, changed)


def extreme():
    # Compare raw integers, even if the conditioning event is very rare.
    cases = 0
    for n, t, answer in product((0, 1, 7, 100), (3, 4, 10, 30), (0, 1)):
        c = 2**t
        # A single surviving source string gives one surviving tuple.
        one, zero = 2*c*answer + 1, 2*c*(1-answer) + 2
        assert (one > zero) == bool(answer)
        assert abs(one-zero) == 2*c + 1 - 2*answer
        p = 3*t*n + t + 8
        q = p-1
        assert 0 < one+zero == 2*c+3 < 2**(p+q+1)
        # A neutral pair for every discarded tuple would dilute the same gap.
        if n:
            wrong_total = 2*c*2**(3*t*n)+3
            assert 2*abs(one-zero) < wrong_total
        cases += 1
    print("Single surviving word cases", cases)


if __name__ == "__main__":
    separated()
    varied_cell()
    extreme()
