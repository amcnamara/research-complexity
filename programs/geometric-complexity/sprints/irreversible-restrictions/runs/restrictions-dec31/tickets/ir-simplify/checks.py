"""Finite controls for the signed selection and specialization arguments."""

from fractions import Fraction as Q
from itertools import product
from math import prod


def plus(x):
    return max(x, 0)


def mean(weights, values):
    return sum(w * v for w, v in zip(weights, values, strict=True))


def normalize(weights):
    return [Q(w, sum(weights)) for w in weights]


def eliminate(rows):
    """Small square or rectangular rational matrices. Return rank and pivot product."""
    a = [list(map(Q, row)) for row in rows]
    rank, volume = 0, Q(1)
    for j in range(len(a[0])):
        i = next((i for i in range(rank, len(a)) if a[i][j]), None)
        if i is None:
            continue
        if i != rank:
            a[i], a[rank] = a[rank], a[i]
            volume = -volume
        pivot = a[rank][j]
        volume *= pivot
        for i in range(rank + 1, len(a)):
            factor = a[i][j] / pivot
            a[i] = [x - factor * y for x, y in zip(a[i], a[rank], strict=True)]
        rank += 1
    return rank, volume if rank == len(a) else Q(0)


def shared_fix():
    def scalar(a, b):
        return b + plus(a - b)

    for x in range(-8, 9):
        a = b = plus(x)
        assert scalar(a, b) == scalar(a, 0) == scalar(0, b) == plus(x)
        assert (scalar(0, 0) == plus(x)) == (x <= 0)
    print("signed reconvergence: each fix valid, double fix fails at x=1")


def bank():
    s, t = 4, 5
    mu = [normalize([1 + j + i for i in range(t)]) for j in range(s)]
    lam = [normalize([0 if j == r else j + 1 for j in range(s)]) for r in range(s)]
    d = []
    for j in range(s):
        e = [Q(i * i + i + 1, 100 + j) for i in range(t)]
        row = [v - mean(mu[j], e) for v in e]
        assert len(set(row)) == t and 0 not in row and mean(mu[j], row) == 0
        d.append(row)

    def gates(x, y):
        return [plus(x + slope * y[j]) for j in range(s) for slope in d[j]]

    def difference(x, y):
        g = gates(x, y)
        rows = [mean(mu[j], g[j * t:(j + 1) * t]) for j in range(s)]
        return min(mean(weights, rows) for weights in lam)

    count = 0
    for *a, b in product(map(Q, range(-2, 3)), repeat=s + 1):
        x = max(a) - b
        y = [plus(v - max(a[:j] + a[j + 1:])) for j, v in enumerate(a)]
        assert sum(v > 0 for v in y) <= 1
        assert b + difference(x, y) == max(*a, b)
        assert b + difference(x, [0] * s) == max(*a, b)
        count += 1

    # Exclusive red-blue edge patches, one per row. Every bank column
    # has a private kink in the sampled restriction to that patch.
    before, after = [], []
    for j in range(s):
        y = [int(k == j) for k in range(s)]
        for z in sorted({Q(0)} | {-v for v in d[j]}):
            for x in (z - Q(1, 100000), z, z + Q(1, 100000)):
                before.append(gates(x, y))
                after.append(gates(x, [0] * s))
    assert eliminate(before)[0] == s * t and eliminate(after)[0] == 1
    print(f"{count} score tuples with ties, bank rank {s * t} then 1")


def block_exceptions():
    # Exhaust sign-generated lines/planes up to sign flips for b=5.
    # Test nontrivial alpha via the pivot formula, including arbitrary real
    # alpha when the two patterns both belong to the span.
    signs = list(product((-1, 1), repeat=5))
    count = 0
    for second in signs:
        first = (1,) * 5
        pivot = next((i for i in range(1, 5) if second[i] != second[0]), 0)
        d = 1 + int(pivot != 0)

        def residual(x):
            return tuple(v - x[0 if s == second[0] else pivot]
                         for v, s in zip(x, second, strict=True))

        exceptions = set()
        for a, t in product(signs, repeat=2):
            x, y = residual(a), residual(t)
            if any(y):
                i = next(i for i in range(5) if y[i])
                alpha = Q(x[i], y[i])
                if not all(z == alpha * w for z, w in zip(x, y, strict=True)):
                    continue
                if abs(alpha) == 1:
                    continue
            elif any(x):
                continue
            exceptions.add(a)
        # In this two-block case the sign must be constant on each block.
        assert exceptions == {a for a in signs if not any(residual(a))}
        assert len(exceptions) == 2**d
        count += len(exceptions)
    print(f"sign subspaces: {count} non-unit-scale pattern incidences")


def specialize():
    # A different omitted row is allowed at each column. Rows 0 and 1
    # both have a forced zero gate. At z=0 all omissions select one of them.
    # The blue formal slope may be nonbinary in the outside coordinates.
    outside = [(1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1)]
    red, blue = (1, 1), (1, -1)
    read = lambda v: Q(sum(v), 2)
    assert read(red) == 1 and read(blue) == 0

    def determinant(z):
        cols = []
        for k, u in enumerate(outside):
            omit = k % 3
            chosen = 1 if omit == 0 else 0
            weights = [Q(0) if j == omit else (1 - z if j == chosen else z)
                       for j in range(3)]
            assert sum(weights) == 1 and weights[omit] == 0
            output = []
            for l in range(4):
                a = u[l] + 2 * k - l
                b = Q(2 * l + k + 3, 3)
                gap = [a * red[i] - b * blue[i] for i in range(2)]
                mixed = []
                for i in range(2):
                    rows = []
                    for j in range(3):
                        # One forced zero at the chosen row, arbitrary second mask.
                        # The hinge offsets are centered for weights 1-z and z.
                        delta = (j + 1) * (l - k + i + 1)
                        first = 0 if j < 2 else gap[i] - z * delta
                        other = gap[i] + (1 - z) * delta if (j + l) % 2 else 0
                        rows.append((1 - z) * first + z * other)
                    mixed.append(u[l] * red[i] - (b * blue[i] + mean(weights, rows)))
                output.append(read(mixed))
            cols.append(output)
        return eliminate(cols)[1]

    # Interpolate one actual minor (entry degree <= 3, order 4) to the
    # specialization where the remaining signed paths have weight zero.
    grid = [Q(i, 14) for i in range(1, 14)]
    at_zero = sum(determinant(z) * prod(-w / (z - w) for w in grid if w != z)
                  for z in grid)
    assert abs(at_zero) == 16 and at_zero == determinant(Q(0))
    print(f"interpolated mixed determinant at zero: {at_zero}")


if __name__ == "__main__":
    shared_fix()
    bank()
    block_exceptions()
    specialize()
