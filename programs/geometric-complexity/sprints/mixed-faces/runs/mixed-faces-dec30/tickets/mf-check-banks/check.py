"""Exact controls for the two-label face and integer rounding in the review."""

from fractions import Fraction
from itertools import product


def atom(s, x, y):
    # Singles, selector pair, selector-bank matrix, bank-bank matrix.
    return (s + x + y + (s[0] * s[1],)
            + tuple(t * z for t in s for z in x + y)
            + tuple(u * v for u in x for v in y))


def winners(m, test):
    words = list(product((0, 1), repeat=m))
    face = []
    for s, x, y in product(product((0, 1), repeat=2), words, words):
        loss = 1 - sum(s) + 2 * s[0] * s[1]
        for t, (side, q) in zip(s, test):
            loss += sum(t * (u + (1 - 2 * u) * v) for u, v in zip(q, (x, y)[side]))
        assert loss >= 0
        if loss == 0:
            face.append(atom(s, x, y))
    return face


def corrected(m, test, point):
    start = 3 + 2 * m
    for a, b in product(range(m), repeat=2):
        z = point[-m * m + a * m + b]
        for j, (side, q) in enumerate(test):
            block = start + j * 2 * m
            z -= q[a] * point[block + m + b] if side == 0 else q[b] * point[block + a]
        yield z


def face_test(m):
    words = list(product((0, 1), repeat=m))
    choices = list(product(range(2), words))
    for test in product(choices, repeat=2):
        face = winners(m, test)
        direct = set()
        for j, (side, q) in enumerate(test):
            for free in words:
                x, y = (q, free) if side == 0 else (free, q)
                direct.add(atom((1 - j, j), x, y))
        assert len(face) == 2 ** (m + 1) and set(face) == direct
        assert all(not any(corrected(m, test, point)) for point in face)

    # Match both overlapping projections using different joint laws.
    test = ((0, words[0]), (1, words[-1]))
    face = winners(m, test)
    center = tuple(Fraction(sum(col), len(face)) for col in zip(*face))
    u = atom((1, 0), words[-1], words[0])
    v = atom((1, 0), words[0], words[-1])
    second = tuple(Fraction(i + 3 * j, 4) for i, j in zip(u, v))
    assert center[2:2 + 2 * m] == second[2:2 + 2 * m]
    fake = center[:-m * m] + second[-m * m:]
    assert center[-m * m:] == (Fraction(1, 4),) * (m * m)
    assert fake[-m * m:] == (0,) * (m * m)
    assert set(corrected(m, test, fake)) == {Fraction(-1, 4)}
    print(f"m={m}: {len(choices)**2} faces, {len(face)} winners per face, "
          "spurious mixture violates every mixed identity")


def rounding():
    # b = 2**(ell-1) - 1, making log2(2b+2) exact.
    for m, ell in product((128, 129, 255, 256, 1024), (1, 2, 3, 8, 16, 17, 64, 4096)):
        s = m * m // 16
        h = m // (64 * ell)
        mean = Fraction(m**3, 1024**2 * ell * (s + 1))
        assert mean <= Fraction(m, 128 * ell) and 2 * mean < h + 1
        assert 8 * (2 * m + s + h) <= m * m
        assert 1 + h * (ell - 1) - Fraction(m, 5) <= -Fraction(m, 8)
        h = m // (8 * ell)
        assert 2 * Fraction(m, 2**17 * ell) < h + 1
        assert Fraction(m * m, 8) + h <= Fraction(m * m, 4)
        assert 1 + h * (ell - 1) - Fraction(m, 2) < -1
    print("40 exact parameter checks, including zero list length")


if __name__ == "__main__":
    for size in (1, 2, 3):
        face_test(size)
    rounding()
