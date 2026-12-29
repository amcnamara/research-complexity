"""Check access conventions and the two settings of a single five-sheet box."""
from fractions import Fraction
from itertools import permutations, product

from switch import MOD, SETTINGS, columns

SHEETS = range(5)
ID = tuple(SHEETS)


def follow(*words):
    y = ID
    for word in words:
        y = tuple(word[i] for i in y)
    return y


def inverse(g):
    return tuple(g.index(i) for i in SHEETS)


def moved_pairs(p):
    return [(i, j) for i, j in enumerate(p) if i < j]


def generator(p, i):
    # Signed coordinate of meridian i after eliminating each opposite pair.
    return tuple((int(i == a) - int(i == b)) % MOD for a, b in moved_pairs(p))


def difference(p, probe, access, i):
    # 61 copies of U followed by the conjugate of its inverse, per column unit.
    a = generator(p, access[i])
    b = generator(p, access[probe[i]])
    return tuple(61 * (x-y) % MOD for x, y in zip(a, b, strict=True))


def inverse_matrix(rows):
    a = [[Fraction(v) for v in row] + [Fraction(i == j) for j in SHEETS]
         for i, row in enumerate(rows)]
    # For these positive definite input matrices the leading minors are nonzero.
    for i in SHEETS:
        a[i] = [v / a[i][i] for v in a[i]]
        for j in SHEETS:
            if j != i:
                a[j] = [x - a[j][i] * y for x, y in zip(a[j], a[i], strict=True)]
    return [row[5:] for row in a]


def single_box(p):
    for q in (0, 30):
        # Form the presentation from the two signed hits plus the correction.
        rows = [[int(i == j) + q * (2 * int(i == j) - int(p[i] == j) - int(i == p[j]))
                 for j in SHEETS] for i in SHEETS]
        inv = inverse_matrix(rows)
        for i, j in product(SHEETS, repeat=2):
            entry = -q * inv[i][j]
            pair = sum(a * b for a, b in zip(generator(p, i), generator(p, j), strict=True))
            assert (entry - Fraction(-15 * pair if q else 0, MOD)).denominator == 1
            assert inv[i][j].denominator == (MOD if q and p[i] != i and j in (i, p[i]) else 1)


def terminal():
    # Three triples in the fixed exterior. Activate precisely one triple.
    for k, d in product(range(2, 9), SETTINGS):
        ts = (2, 6, 9)
        for on in (0, 1):
            for i in range(k):
                raw = [0] * (k - 1)
                if i:
                    raw[i-1] = -1 if i == k-1 else -14
                if i != k-1:
                    raw[i] = 1 if i == 0 else 17
                extras = {e: [e * v * int(i == k-1) for v in ts] for e in SETTINGS}
                fixed_word = raw + sum((extras[e] for e in SETTINGS), [])
                # Ensure a bounded number of visits, including the largest coefficient.
                assert sum(map(abs, fixed_word)) <= 205
                kept = raw + extras[d]
                assert tuple(on * v % MOD for v in kept) == tuple(
                    on * v for v in columns(k, d)[i])


def check():
    assert __debug__
    perms = list(permutations(SHEETS))
    trans = [p for p in perms if follow(p, p) == ID and len(moved_pairs(p)) == 2]
    assert len(trans) == 15
    # The optional contour input has M=(12)(34), X=(13)(25), Y=(12)(45).
    m, x, y, z = (1, 0, 3, 2, 4), (2, 4, 0, 3, 1), (1, 0, 2, 4, 3), (4, 3, 2, 1, 0)
    assert follow(m, x, m) == z and follow(z, y) in trans
    assert all(follow(a, b) == (ID if a == b else follow(z, y)) for a, b in product((y, z), repeat=2))

    good = bad = 0
    for p in trans:
        single_box(p)
        for g in perms:
            local = follow(g, p, inverse(g))
            for i in SHEETS:
                assert difference(p, ID, g, i) == (0, 0)
                assert difference(p, local, g, i) == generator(p, g[i])
                good += 2
            # The identical access word with the wrong local involution need not work.
            if any(difference(p, p, g, i) != generator(p, g[i]) for i in SHEETS):
                bad += 1
    assert bad == 15 * (120 - 8)
    terminal()
    print(f"{len(trans)} double transpositions, {good} selector tests, {bad} wrong-frame failures")
    print("Both box slopes, meridian pairing modulo one, terminal words and contour anchor passed")


if __name__ == "__main__":
    check()
