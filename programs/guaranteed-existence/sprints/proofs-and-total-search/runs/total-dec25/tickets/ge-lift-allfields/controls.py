"""Finite controls for prime-power correction, division, and sign cancellation."""

from itertools import product
from math import prod


def expand(a, b):
    """Value and number of signed threshold rectangles in one scalar product."""
    value = {(i, j): 0 for i in range(len(a[0])) for j in range(len(b[0]))}
    count = 0
    for x, y in zip(a, b, strict=True):
        h = max(map(abs, x))
        k = max(map(abs, y))
        for sx, sy in product([-1, 1], repeat=2):
            for i, j in product(range(1, h + 1), range(1, k + 1)):
                left = [sx * t >= i for t in x]
                right = [sy * t >= j for t in y]
                if any(left) and any(right):
                    count += 1
                    for ix, iy in product(range(len(x)), range(len(y))):
                        value[ix, iy] += sx * sy * left[ix] * right[iy]
    return value, count


def lift(p):
    # E=J-Y with U=(1,u,v,b,c). b,c are redundant modulo p.
    # Each of the four summands of Y is valid on its own product support.
    left = list(product(range(p), repeat=2))
    right = range(p)

    def factors(u, v):
        return 1, u, v, (1 + u + v) % p, (1 + 2 * u + v) % p

    def partners(t):
        # t and 1-t split the constant. Coefficients of u and v cancel.
        return (1, -((-(t + 2 * (1 - t))) % p), -((-1) % p), -(t % p), -((1 - t) % p))

    # C has rows (1,1), (1,2), (1,1). Take 2 modulo p.
    C = [[1, 1], [1, 2 % p], [1, 1]]
    U = [factors(*x) for x in left]
    V = [partners(y) for y in right]

    def dot(x, y):
        return sum(a * b for a, b in zip(x, y, strict=True))

    def div(a):
        assert a % p == 0
        return a // p

    def newleft(row):
        return row[:3] + tuple(
            div(row[j + 3] - dot(row[:3], col))
            for j, col in enumerate(zip(*C, strict=True))
        )

    def newright(row):
        return (
            tuple(div(row[j] + dot(col, row[3:])) for j, col in enumerate(C)) + row[3:]
        )

    a = list(zip(*map(newleft, U), strict=True))
    b = list(zip(*map(newright, V), strict=True))
    assert max(abs(x) for row in a + b for x in row) <= 1 + 5 * p
    values, count = expand(a, b)
    assert count <= 4 * 5 * (1 + 5 * p) ** 2
    out = []
    for i, x in enumerate(U):
        for j, y in enumerate(V):
            Y = -dot(x[1:], y[1:])
            E = 1 - Y
            T = values[i, j]
            assert T * p == E
            assert (2 * Y - Y * Y - 1) % (p * p) == 0
            assert (1 - (1 - Y) ** 3 - 1) % (p**3) == 0
            assert Y + p * T == 1
            out.append((Y, T))
    assert len({y for y, _ in out}) > 1
    return count, sorted(set(out))


def composite(parts):
    b = prod(p**e for p, e, _ in parts)
    weights = [pow(b // (p**e), -1, p**e) for p, e, _ in parts]
    h, rem = divmod(
        sum(u * (b // (p**e)) for u, (p, e, _) in zip(weights, parts, strict=True)) - 1,
        b,
    )
    assert rem == 0 and 0 <= h < len(parts)
    count = 0
    for case in product(*(data for _, _, data in parts)):
        total = -h * b
        for u, (p, e, _), (Y, T) in zip(weights, parts, case, strict=True):
            scale = b // (p**e)
            repaired = scale * Y * sum((1 - Y) ** j for j in range(e)) + b * T**e
            assert repaired == scale
            total += u * repaired
        assert total == 1
        count += 1
    return b, count


def spectral(n):
    # The test factor is a product of signs on consecutive pairs of addresses.
    # Choosing the Bob sign from the row sum attains the squared bound.
    rows = range(1 << n)
    signs = [(-1) ** sum(((a >> i) & 3) == 3 for i in range(0, n, 2)) for a in rows]
    gram = [[0] * len(rows) for _ in rows]
    score = 0
    for b0, b1 in product(rows, repeat=2):
        col = [(-1) ** ((b0 & ~a) | (b1 & a)).bit_count() for a in rows]
        score += abs(sum(s * c for s, c in zip(signs, col, strict=True)))
        for u, v in product(rows, repeat=2):
            gram[u][v] += col[u] * col[v]
    assert all(
        gram[u][v] == (u == v) * len(rows) ** 2 for u, v in product(rows, repeat=2)
    )
    assert score**2 * len(rows) == len(rows) ** 6
    return score, len(rows) ** 3


if __name__ == "__main__":
    parts = []
    for prime, power in [(2, 3), (3, 2), (5, 1)]:
        cnt, data = lift(prime)
        parts.append((prime, power, data))
        print("prime, thresholds, distinct totals", prime, cnt, len(data))
    print("scalar, combined cases", composite(parts))
    for count in [2, 4]:
        print("reads, correlation fraction", count, spectral(count))
