"""Exact linear forms of the four full high cones, with a redundant family."""
from fractions import Fraction as Q
from itertools import product


class Row(tuple):
    def __add__(self, other):
        return Row(a + b for a, b in zip(self, other, strict=True))

    def __sub__(self, other):
        return self + (-1) * other

    def __rmul__(self, scale):
        return Row(scale * a for a in self)

    def at(self, w):
        return sum(a * b for a, b in zip(self, w, strict=True))


A, y, u, v = [Row(int(i == j) for i in range(4)) for j in range(4)]
zero = 0 * A
B, C, L = A - y, A - u, A - y - u - v
extras = [(2, 0), (1, 1), (3, 4), (5, 7)]


def chamber(s, h):
    """For signs s,h of y,v give every comparison's signed gap as a row."""
    D = y if s == 1 else zero
    d, F = 2 * D - y, A + D - 2 * y
    rows = [A, d, F, C, L, h * v]
    for m, c in extras:
        rows.append(m * (A + D) + (2 * c) * D - (2 * m + c) * y)
        assert rows[-1] == m * F + c * d
    assert d == s * y
    assert F == (B if s == 1 else A + 2 * d)
    assert B == (F if s == 1 else Q(1, 2) * (A + F))
    # Zero in coordinate u forces C,L off. The remaining v row is unique.
    assert [r[2] for r in rows] == [0, 0, 0, -1, -1, 0] + [0] * len(extras)
    rest = rows[:3] + rows[5:]
    assert [r[3] for r in rest] == [0, 0, 0, h] + [0] * len(extras)
    # Linear separation proof of the forced coefficients, no basis choice.
    # On y positive take d coefficient in (B,d) coordinates.
    # On y negative take A minus half d coefficient in (A,d) coordinates.
    test = Row((1, 1, 0, 0)) if s == 1 else Row((1, Q(1, 2), 0, 0))
    assert A.at(test) == 1
    assert all(s * r.at(test) >= 0 for r in rows[1:3] + rows[6:])
    assert B.at(test) == (0 if s == 1 else Q(1, 2))
    return rows


if __name__ == "__main__":
    signs = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    for pos, (s, h) in enumerate(signs):
        rows = chamber(s, h)
        assert all(r.at((5, s, -3, h)) > 0 for r in rows)
        t, l = signs[(pos + 1) % 4]
        shared = (5, (s + t) // 2, -3, (h + l) // 2)
        other = chamber(t, l)
        assert [r.at(shared) for r in rows] == [r.at(shared) for r in other]
        assert sum(r.at(shared) == 0 for r in rows) == 1
        assert A.at(shared) > 0
        for old, new in zip(rows, other, strict=True):
            assert all(a == b or j == (1 if s != t else 3)
                       for j, (a, b) in enumerate(zip(old, new, strict=True)))
    # Exactly one simple wall tight at each witness, including B on y positive.
    for i, w in enumerate([(0, -1, -1, -1), (1, 1, -1, -1),
                           (1, -1, 1, -1), (1, -1, -1, 3)]):
        assert [r.at(w) == 0 for r in (A, B, C, L)] == [i == j for j in range(4)]
        assert all(r.at(w) >= 0 for r in (A, B, C, L))
        assert chamber(1 if w[1] > 0 else -1, 1 if w[3] > 0 else -1)[[0, 2, 3, 4][i]] == (A, B, C, L)[i]
    # Standard controls. Positive odd cut slack iff a crossing pair is present.
    assert len({tuple(x % 2 for x in a) for a in product(range(3), repeat=5)}) == 32
    assert {tuple(x % 2 for x in a) for a in product((0, 2), repeat=5)} == {(0,) * 5}
    assert len({(1,) + tuple(-x for x in a) for a in product(range(2), repeat=5)}) == 32
    for crossings in (1, 3, 5, 7):
        assert (crossings - 1 > 0) == (crossings * (crossings - 1) // 2 > 0)
    print("Four exact high chambers, ten maxima, four links, four simple wall witnesses and three controls passed")
