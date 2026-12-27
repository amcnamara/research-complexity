"""Finite checks for the fresh-coin and signed-rectangle arguments."""

from itertools import product
from count import partitions, intact


def rectangle(rows):
    x = {a for a, _ in rows}
    y = {b for _, b in rows}
    return set(product(x, y)) == set(rows)


def visits():
    # First visit consumes the first datum using 1+x steps. First draw
    # after the crossing is compared with y. Other draws are ignored.
    pairs = list(product(range(2), repeat=2))
    streams = list(product(range(2), repeat=3))
    flat = lambda z, x, y: z[1+x] == y
    reset = lambda z, x, y: z[2] == y
    for x, y in pairs:
        assert sum(flat(z, x, y) for z in streams) == 4
        assert sum(reset(z, x, y) for z in streams) == 4
    diagonal = {(x, y) for x, y in pairs if flat((0, 0, 1), x, y)}
    assert diagonal == {(0, 0), (1, 1)} and not rectangle(diagonal)
    failures = 0
    for z in streams:
        for answer in range(2):
            for func in (flat, reset):
                rows = {(x, y) for x, y in pairs if func(z, x, y) == answer}
                if not rectangle(rows):
                    assert func == flat
                    failures += 1
    assert failures == 8
    return failures


def cut_count(m):
    tested = 0
    for row in partitions(2*m):
        for s, joined in enumerate(intact(row)):
            edges = [(row[i], row[m+(i+s) % m]) for i in range(m)]
            colorings = 1 << (max(row)+1)
            crossings = sum(((z >> x) ^ (z >> y)) & 1
                            for z in range(colorings) for x, y in edges)
            assert 2*crossings == (m-joined)*colorings
            tested += 1
    return tested


def signs(t):
    # No restriction on the row or column set or its signs. For a fixed
    # signed row mask the sum of absolute column totals is the exact
    # largest numerator obtainable by choosing the signed column mask.
    n = 1 << t
    columns = [[(-1)**((x & y).bit_count()) for x in range(n)] for y in range(n)]
    best = 0
    for row in product((-1, 0, 1), repeat=n):
        bias = sum(abs(sum(a*b for a, b in zip(row, col))) for col in columns)
        assert bias*bias <= n**3
        best = max(best, bias)
    return best


if __name__ == "__main__":
    print("flat nonproducts out of 16", visits())
    print("partition/shift counts", [cut_count(m) for m in range(1, 5)])
    print("largest signed numerators", [signs(t) for t in range(4)])
