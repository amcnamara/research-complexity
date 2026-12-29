"""Exact arithmetic controls for the two averages and the range bound."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt, prod


def falling(x, size):
    return prod(x - i for i in range(size))


def differences(seq, steps):
    for _ in range(steps):
        seq = [b - a for a, b in zip(seq, seq[1:])]
    return seq


def projection(n):
    # Each monomial chooses particular, noninterchangeable labels.
    # A source variable lives in 0..n-2. Sink variables follow in two banks.
    ns = n - 1
    width = ns + 2 * n
    supports = [sum(1 << i for i in subset)
                for degree in range(5)
                for subset in combinations(range(width), degree)]
    count = 0
    for k in range(1, n + 1):
        # An actual first pool consists of blue sources here. Opposite-colour
        # source variables are identically zero on this restriction.
        rows = []
        for A, B in product(combinations(range(ns), k - 1), combinations(range(n), k)):
            source = sum(1 << i for i in A)
            sink = sum(1 << (i + ns) for i in B)
            rows.append((source | (sink << n), source | sink))
        assert len(rows) == comb(ns, k - 1) * comb(n, k)
        for mask in supports:
            h = (mask & ((1 << ns) - 1)).bit_count()
            blue = ((mask >> ns) & ((1 << n) - 1)).bit_count()
            red = (mask >> (ns + n)).bit_count()
            j = blue + red
            sign = int(blue == 0) - int(red == 0)
            actual = sum(int(r & mask == mask) - int(b & mask == mask) for r, b in rows)
            expected = F(sign * falling(k - 1, h) * falling(k, j),
                         falling(ns, h) * falling(n, j))
            assert F(actual, len(rows)) == expected
            assert sign * falling(-1, h) * falling(0, j) == 0
            count += 1
    print(f"Checked {count} labelled monomial averages (n={n}, through degree 4)")


def chebyshev(d, u):
    left, right = 1, u
    for _ in range(1, d):
        left, right = right, 2 * u * right - left
    return right


def kernel(L, d, z):
    if z == 0:
        return F(1)
    t = F(2 * z, L)
    return (1 - chebyshev(d, 1 - t)) / (t * d**2)


def ranges(n):
    L = 2 * n - 1
    top = isqrt(2 * L - 1) + 1
    cases = 0
    for d in range(1, top + 1):
        values = [kernel(L, d, z) for z in range(d + 3)]
        assert not any(differences(values, d))
        quotients = [(1 - values[z]) / z for z in range(1, len(values))]
        assert not any(differences(quotients, d - 1))
        for k in range(1, n + 1):
            z = 2 * k - 1
            f = kernel(L, d, z)
            g = (1 - f) / z
            assert 0 <= f <= min(1, F(L, z * d**2))
            assert f + z * g == 1 and g >= 0
            # Affine in the two counts, so corners test the whole rectangle.
            for r, s in product((0, k), (0, k - 1)):
                value = (g + f) * r + (g - f) * s
                error = max(0, -value, value - 1)
                assert error <= F(L, 2 * d**2)
                if d == top:
                    assert error == 0
                if (r, s) == (k, k - 1):
                    assert value == 1
                if (r, s) == (0, 0):
                    assert value == 0
                cases += 1
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    projection(6)
    print("Range tests for 2 through 64 sinks:", sum(ranges(n) for n in range(2, 65)))
