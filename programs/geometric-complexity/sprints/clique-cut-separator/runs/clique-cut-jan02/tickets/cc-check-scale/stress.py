"""Exact adverse examples and factor checks. Run with python3 (no packages)."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod


def position(x, n):
    """Expand in prefix signs, independently of the suffix recursion."""
    sign = 1
    total = 0
    for i in reversed(range(n)):
        sign *= 1 if x >> i & 1 else -1
        total += sign << i
    return total


def factors(x, n, num, den):
    """Row and column factors for den*D-num*H and ell^2*H-D, separately."""
    ell = 2 << n
    left, right, upper_left, upper_right = [], [], [], []
    suffix = 0
    for i in range(n):
        bit = x >> i & 1
        half = (1 << i) + suffix
        a = 2 * half
        assert 2 <= a <= ell
        for s in (0, 1):
            row, col = int(bit == s), int(bit != s)
            left.extend((row * den * a, row * (den * a - num)))
            right.extend((col * (a - 1), col))
            upper_left.extend((row * (ell - a), row * a))
            upper_right.extend((col * ell, col * (ell - a)))
        suffix = half if bit else -half
    assert suffix == position(x, n)
    for vec in (left, right, upper_left, upper_right):
        assert len(vec) == 4 * n and min(vec) >= 0
    return left, right, upper_left, upper_right


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def transfers(n, words):
    vals = {x: position(x, n) for x in words}
    if len(words) == (1 << n):
        assert sorted(vals.values()) == list(range(1 - (1 << n), 1 << n, 2))
    for num, den in [(1, 1), (2, 27)]:
        data = {x: factors(x, n, num, den) for x in words}
        for x, y in product(words, repeat=2):
            h = (x ^ y).bit_count()
            d = (vals[x] - vals[y]) ** 2
            assert x == y or d >= 4
            assert dot(data[x][0], data[y][1]) == den * d - num * h
            assert dot(data[x][2], data[y][3]) == (2 << n) ** 2 * h - d
    return len(words) ** 2


def table(xs, ys):
    return [[(int(x, 2) ^ int(y, 2)).bit_count() for y in ys] for x in xs]


def det2(h, e):
    (a, b), (c, d) = h
    return (a - e) * (d - e) - (b - e) * (c - e)


def adverse():
    assert table(["0"], ["1"]) == [[1]]
    assert (position(0, 1) - position(1, 1)) ** 2 == 4
    rows, cols = ["000000", "111000"], ["100100", "000111"]
    h = table(rows, cols)
    assert h == [[2, 3], [3, 6]]
    e = Q(3, 2)
    # The quadratic terms cancel, so two evaluations determine the affine determinant.
    assert det2(h, 0) == 3 and det2(h, 1) == 1 and det2(h, e) == 0
    assert det2(h, e - Q(1, 2**4096)) > 0
    for scale in [Q(1, 2**4096), Q(1), Q(2**4096)]:
        left, right = [scale, 3 * scale], [1 / (2 * scale), 3 / (2 * scale)]
        for l, r in [(left, right), ([0, 0], right), (left, [0, 0])]:
            s = max(l)
            u, v = ([a / s for a in l], [a * s for a in r]) if s and max(r) else ([0, 0], [0, 0])
            assert max(u) <= 1 and max(v) <= 6
            for i, j in product(range(2), repeat=2):
                assert u[i] * v[j] == l[i] * r[j]
                if s and max(r):
                    assert u[i] * v[j] == h[i][j] - e
                    d = (position(int(rows[i], 2), 6) - position(int(cols[j], 2), 6)) ** 2
                    # g=3 and c=1/(g^2 e). No extra constant atom.
                    assert 9 * (Q(2, 27) * u[i] * v[j] + d - Q(2, 27) * h[i][j]) == 9 * d - 1
    h = table(["000", "110"], ["100", "001"])
    assert h == [[1, 1], [1, 3]] and det2(h, 0) == 2 and det2(h, 1) == 0
    h = table(["0000", "1100"], ["0010", "0001"])
    assert h == [[1, 1], [3, 3]]
    for e in (Q(1, 2**4096), Q(1, 3), Q(1)):
        assert det2(h, e) == 0 and h[1][0] - e > 0


def ceil_log(n):
    return (n - 1).bit_length()


def det3(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def vander(p):
    return prod(p[j] - p[i] for j in range(3) for i in range(j))


def last_edge(m, plus, minus):
    """All preceding fields agree. The common prefix preserves squared distances."""
    def field(v):
        assert 0 <= v < 4 and m >= 2
        # All but two bits are zero, with alternating signs in the expansion.
        zeros = ((-1) ** (m - 2) - (1 << (m - 2))) // 3
        return 4 * zeros + (-1) ** (m - 2) * position(v, 2)

    return (field(plus) << m) + (-1) ** (m - plus.bit_count()) * field(minus)


def grid():
    for m, a, b in product(range(2, 10), range(4), range(4)):
        assert last_edge(m, a, b) == position((a << m) + b, 2 * m)
    k = 9
    d = comb(k, 2)
    h0 = factorial(d) << (k * (d - 1))
    # Raise the interior of the logarithm to the fourth power before rounding.
    exponent = (ceil_log((8 * h0) ** (4 * d) << (d * (d + 1))) + 3) // 4
    b = ceil_log(4 * h0 * (1 << exponent) + 2)
    m = d * b
    xs = [last_edge(m, i, i) for i in range(3)]
    ys = [last_edge(m, i, i + 1) for i in range(3)]
    assert len(set(xs + ys)) == 6
    distance = [[(x - y) ** 2 for y in ys] for x in xs]
    # This is the exact coefficient of g^6 in det(g^2 D - J).
    coefficient = det3(distance)
    assert coefficient == 2 * vander(xs) * vander(ys) != 0
    assert det3([[z - 1 for z in row] for row in distance]) == coefficient
    return d, b, 2 * d * m, coefficient.bit_length()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    adverse()
    pairs = sum(transfers(n, range(1 << n)) for n in range(1, 8))
    long = transfers(257, [((1 << 253) - 1) * 16 + j for j in range(16)])
    print("Shift cases passed. Ordered pairs at each multiplier:", pairs, "short and", long, "long")
    print("First grid (edges, b, N, determinant coefficient bits):", grid())
