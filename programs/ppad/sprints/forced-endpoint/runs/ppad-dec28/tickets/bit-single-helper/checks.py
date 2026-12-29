"""Finite arithmetic controls for correlation.md and selector.md. Python 3.12+."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product


def spaces(n):
    """All spans, by adjoining one direction at a time."""
    empty = frozenset([0])
    todo = [empty]
    seen = {empty}
    while todo:
        space = todo.pop()
        yield sorted(space)
        for row in range(1 << n):
            other = space.union(y ^ row for y in space)
            if other not in seen:
                todo.append(other)
                seen.add(other)


def fields(space, n, active, flipped):
    # exp(2 beta) = 2. Multiply all weights by sqrt(2)**|active|.
    weight = [1 << ((~(y ^ flipped)) & active).bit_count() for y in space]
    z = sum(weight)
    sign = [[1 - 2 * ((y >> i) & 1) for y in space] for i in range(n)]
    means = [sum(s * w for s, w in zip(row, weight)) for row in sign]
    num = []
    for i in range(n):
        for j in range(n):
            joint = sum(a * b * w for a, b, w in zip(sign[i], sign[j], weight))
            num.append(z * joint - means[i] * means[j])
    return z, means, num


def comparison(n=4):
    size = tests = failures = 0
    for space in spaces(n):
        size += 1
        _, _, full = fields(space, n, (1 << n) - 1, 0)
        for active in range(1 << n):
            z0, _, upper = fields(space, n, active, 0)
            f = active
            while True:
                z, _, pair = fields(space, n, active, f)
                for actual, bound, all_on in zip(pair, upper, full):
                    # Numerator comparisons at equal and enlarged active sets.
                    assert abs(actual) <= bound
                    assert abs(actual) << (n - active.bit_count()) <= all_on
                    failures += abs(actual) * z0**2 > bound * z**2
                    tests += 1
                if f == 0:
                    break
                f = (f - 1) & active
    assert (size, tests) == (67, 86832) and failures
    print("spaces, ordered tests, failed normalized comparisons", size, tests, failures)


def clipping():
    # Each macro-coordinate stands for 4096 identical coordinates.
    # The individual field log(2)/8192 lies in the t=64 interval.
    def mean(flip):
        z, means, _ = fields([0, 15], 4, 15, flip)
        return Q(means[0], z)

    def clip(m):
        return min(1, max(0, m + Q(1, 2)))

    m = [mean(mask) for mask in (0, 1, 2, 3)]
    assert m == [Q(15, 17), Q(3, 5), Q(3, 5), 0]
    assert 1 - m[0]**2 == Q(64, 289) < 1 - m[3]**2 == 1
    a, b, c, d = map(clip, m)
    assert b - a == c - a == 0 and d - b - c + a == -Q(1, 2)
    print("means, mixed difference", m, d - b - c + a)


def lifts():
    # Consecutive aligned switches at a copy boundary. Each two-bit lift
    # is stored as an integer from 0 to 3. Compare gate evaluation to counts.
    rows = Counter()
    frozen = {}
    mass = 0
    for bits in product(range(4), repeat=6):
        a, b, c, d, e, f = (bit.bit_count() & 1 for bit in bits)
        up = int(c + d - a - b == 2)
        down = int(c + d - e - f == 2)
        z = int((not (a or b)) and (c and d))
        assert z == up
        rows[up, down] += 1
        # The old identity B is one at every setting of the remaining inputs.
        x = 1 - 3 * up + 5 * up * down
        y = -2 + 3 * up + 6 * down - 6 * up * down
        assert (x, y)[z] == 1
        assert x + y - x * y == 1
        frozen[up, down] = (x, y)
        # Each single pattern is counted 16 times over the two spare sites.
        mass += Q(6 * up + 6 * down, 16) + 11 * up * down
    assert mass == 896
    assert rows == {(0, 0): 3648, (0, 1): 192, (1, 0): 192, (1, 1): 64}
    assert frozen == {(0, 0): (1, -2), (0, 1): (1, 4), (1, 0): (-2, 1), (1, 1): (3, 1)}
    print("rows, frozen sums, extra units", dict(rows), frozen, mass)


def scales():
    # Integer versions of the window and cardinality inequalities.
    for t in range(64, 4160):
        N = 1 << (24 + (t - 1).bit_length())
        h = N.bit_length() - 1 + 14
        q = N // (64 * 4097 * 8)
        assert q >= 7 * t
        assert 8 * (q - t) > 2 + 4 * t
        assert 2 ** (t // 16) >= 16
        for n in (4096 * N, 4096 * N + 1, N**3):
            m = (8 * n - 1).bit_length()
            M = 1 << m
            S = 512 * (2 * m - 1) * M // 2
            W = (m // h) * (M // (16384 * N))
            assert W * (1 << 49) * t * h >= S
    print("4096 scales, three physical sizes each")


if __name__ == "__main__":
    comparison()
    clipping()
    lifts()
    scales()
