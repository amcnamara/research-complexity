"""Exact tests for the forced choices and the singleton charge. Standard library."""
from fractions import Fraction
from itertools import combinations, product
from math import prod

SIGNS = (-1, 1)


def rank(columns):
    """Integer elimination with no division."""
    pivots = {}
    for col in columns:
        for k, b in sorted(pivots.items()):
            if col[k]:
                col = tuple(b[k] * x - col[k] * y for x, y in zip(col, b))
        if any(col):
            pivots[next(i for i, x in enumerate(col) if x)] = col
    return len(pivots)


def threshold():
    # Two output coordinates and one edge. Both signs have two directions
    # in each group. All eight moment parameters are distinct.
    labels = []
    for side, a, _ in product(range(2), SIGNS, range(2)):
        y = 1, 1 + len(labels)
        coeff = (1, 0, a) if side == 0 else (0, 1, -a)
        labels.append((side, a, tuple(t * z for t in coeff for z in y)))
    first = []
    for h, r, c, x in product(SIGNS, repeat=4):
        target = [tuple(t * z for t in (7 * r + h, 7 * c, x) for z in y)
                  for y in ((1, 0), (0, 1))]
        preferred = (h * x, c * r * h * x)
        correct = [j for j, (side, a, _) in enumerate(labels) if preferred[side] == a]
        for size in range(4, 7):
            altered = False
            for ids in combinations(range(len(labels)), size):
                cols = [labels[j][2] for j in ids]
                if rank(cols) != rank(cols + target):
                    continue
                if not set(correct).issubset(ids):
                    altered = True
                elif size < 6:
                    # No null combination lets one change coefficients either.
                    assert rank(cols) == size
            if altered:
                first.append(size)
                break
    assert first == [6] * 16
    print("Coupled two-output edge, first altered lists", len(first), "of size", first[0])


def check_inverse(d):
    # For consecutively numbered labels each selected basis is a translate
    # of this one. Interpolation gives rows of the inverse moment matrix.
    for i in range(1, d + 1):
        row = [Fraction(1)]
        for j in range(1, d + 1):
            if i == j:
                continue
            row = [(a - j * b) / (i - j) for a, b in zip([0] + row, row + [0])]
        assert all(row)
        for k in range(1, d + 1):
            assert sum(v * k ** e for e, v in enumerate(row)) == int(k == i)


def singleton(table):
    # No scalar splitting of the activity. Both components are tested jointly.
    norm = sum(a * a + b * b for a, b in table)
    if not norm:
        return 0, 0
    mass = sum(sum(w[k] * v[j] for w, v in zip(words, table)) ** 2
               for k in range(u) for j in range(2))
    return (Fraction(mass, len(words) * norm),
            Fraction(sum(any(v) for v in table), len(words)))


def test_blocks():
    # A smaller graph K_{2,2}, with u = 9, tests the same identities.
    # Coordinates in a pattern basis can be combined into any vector values.
    check_inverse(u)
    M = u ** 2
    tables = [[] for _ in range(5)]
    escape = []
    for word in words:
        h, *rest = word
        r, c = rest[:2], rest[2:4]
        x = (rest[4:6], rest[6:8])
        a = [tuple(h * v for v in row) for row in x]
        b = [tuple(c[j] * r[i] * a[i][j] for i in range(2)) for j in range(2)]
        alpha, beta = [M * v + h for v in r], [M * v for v in c]
        for i, j in product(range(2), repeat=2):
            assert alpha[i] * a[i][j] - beta[j] * b[j][i] == x[i][j]
            # Switch row 0 to a separately paid constant pattern.
            if i == 0:
                alt = c[j] * r[i]
                assert M * r[i] + h * a[i][j] - beta[j] * alt == x[i][j]
        tables[0].append((alpha[0] * int(a[0] == (1, -1)), 0))
        tables[1].append((alpha[0] * a[0][0] - beta[0] * b[0][0],
                          alpha[1] * a[1][1] - beta[1] * b[1][1]))
        tables[2].append((alpha[0] * prod(a[0]), beta[1] * prod(b[1])))
        tables[3].append((alpha[0] * (a[0][0] + a[0][1])
                          - sum(beta[j] * b[j][0] for j in range(2)), 0))
        tables[4].append((alpha[1] * int(a[1] == (-1, 1)) + 7 * h,
                          beta[0] * int(b[0] == (1, 1)) - 3 * h))
        escape.append((h * int(a[0] == (1, -1)), 0))
    # The raw score on a row indicator equals (M² + q + 1)/(2^q (M² + 1)).
    pairs = [singleton(table) for table in tables]
    assert pairs[0] == (Fraction(M*M+3, 4*(M*M+1)), Fraction(1, 4))
    assert pairs[1] == (1, 1) and pairs[2] == (0, 1) and pairs[3] == (1, Fraction(1, 2))
    assert all(e <= 9*p + Fraction(6, M*M) for e, p in pairs)
    assert singleton(escape) == (Fraction(3, 4), Fraction(1, 4))
    print("K2,2 sign words", len(words), "energy/activity pairs",
          [(str(e), str(p)) for e, p in pairs])
    for q in (2, 4, 8, 16, 32, 64, 128):
        n = 2**q
        side = 1 + (q + 2) * n
        assert side * (1 + 2*n*2**q) <= side**3
        assert (2*n + 1)*side * q <= 2 * side**2
        assert 2 * (2*n + 1 + n) < 3 * (2*n + 1)


if __name__ == "__main__":
    u = 9
    words = tuple(product(SIGNS, repeat=u))
    threshold()
    test_blocks()
