"""Exact finite controls for dual.md. No optimization routine is used."""
from fractions import Fraction as F
from itertools import combinations, product


def split():
    choices = [(F(i, 4), F(j, 4), F(k, 4))
               for i in range(5) for j in range(i + 1) for k in range(5 - i)]
    count = 0
    for (f, u, z), (g, v, t) in product(choices, repeat=2):
        a, b = min(u, v), min(f - u, g - v)
        c, d = min(z, t), min(1 - f - z, 1 - g - t)
        lo, hi = a + c, 1 - b - d
        for h, p, q in ((f, u, z), (g, v, t)):
            assert a <= p <= h - b and c <= q <= 1 - h - d
            assert h - b + (1 - h - d) == hi
            assert lo <= p + q <= hi
        assert hi - lo >= abs(f - g)
        count += 1

    # Both extremes of x3 in the segment test. The last check
    # tests the three slacks on the auxiliary extension.
    for i in range(17):
        s = F(i, 16)
        coupled = [(s*f, f-s*f, s*(1-f), 1-f-s*(1-f)) for f in (0, 1)]
        assert list(map(min, zip(*coupled))) == [0] * 4
        assert max(s, 1-s) >= F(1, 2)
        r = F(3, 4)
        assert min(r-s+F(1, 2), r+s-F(1, 2), 1-r) > 0
    print("split pairs", count, "segment positions", 17)


def cube(n, k):
    labels = range(k)
    rows = [row for m in range(1, k + 1) for row in combinations(labels, m)]
    vertices = list(product((0, 1), repeat=n))
    pairs = list(combinations(range(n), 2))
    def image(x):
        return tuple(x[i] * x[j] for i, j in pairs)
    # Every two-bit fiber has a unique word. These coordinates are extreme.
    for i, j in combinations(labels, 2):
        word = tuple(int(b in (i, j)) for b in range(n))
        assert [x for x in vertices if image(x) == image(word)] == [word]

    def gap(row, theta):
        # Evaluate the actual generator prices, including outside bits.
        slopes = [(n + 1) * (i in row) - len(row) for i in range(n)]
        return sum(max(0, a) - a*t for a, t in zip(slopes, theta, strict=True))

    best = k*k // 4
    chosen = [int(i < k) for i in range(n)]
    assert max(gap(row, chosen) for row in rows) == best
    layer = [row for row in rows if len(row) == k // 2]
    for theta in product((F(0), F(1, 2), F(1)), repeat=n):
        assert sum(gap(row, theta) for row in layer) >= best * len(layer)
    return 3**n


if __name__ == "__main__":
    split()
    print("cube translations", sum(cube(n, k) for n in range(2, 7)
                                   for k in range(2, n+1)))
