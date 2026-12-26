"""Rational controls for the visible sign blocks in the 08:35:58 report."""

from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def sign(i, j):
    return 1 - 2 * ((i & j).bit_count() & 1)


def bilinear(x, y):
    return sum(a * b * sign(i, j) for i, a in enumerate(x) for j, b in enumerate(y))


def check_network(k, denominator):
    # Evaluate the actual tables. The closed form is used only for assertions.
    r = 2 * k
    tau = F(1, denominator)
    assert k & (k - 1) == 0 and tau * k**2 < 1

    def h(i, label):
        return sign(i + 1, label)

    def message(word, first=0):
        if len(word) == 1:
            return [1 + tau * word[0] * h(first, j) for j in range(r)]
        half = len(word) // 2
        left = message(word[:half], first)
        right = message(word[half:], first + half)
        result = []
        for out in range(r):
            total = F(0)
            for i, j in product(range(r), repeat=2):
                coeff = sum(h(first + d, out) * h(first + d, i if d < half else j)
                            for d in range(len(word)))
                weight = 1 + tau * coeff
                assert weight > 0
                total += weight * left[i] * right[j]
            result.append(total / r**2)
        return result

    root = {}
    for i, j in product(range(r), repeat=2):
        root[i, j] = 1 + tau * sum(sign(a, b) * h(a, i) * h(b, j)
                                   for a, b in product(range(k), repeat=2))
        assert root[i, j] > 0
    vectors = {word: message(word) for word in product((-1, 1), repeat=k)}
    power = 2 * k.bit_length() + 1
    for x, y in product(vectors, repeat=2):
        value = sum(c * vectors[x][i] * vectors[y][j]
                    for (i, j), c in root.items()) / r**2
        assert value == 1 + tau**power * bilinear(x, y)
        assert bilinear(x, y)**2 <= k**3
    return len(vectors)**2


def check_cuts(k, n, limit):
    # Vary x only, fixing interior y to +1. Symmetry handles the reverse.
    # Other blocks cancel exactly in the ratio of the two ratios.
    delta = F(1, 4 * n * isqrt(k))
    assert k == isqrt(k)**2 and n % (2 * k) == 0
    assert delta**2 * k**3 < F(1, 4)
    lam = 1 + F(1, 2 * n)
    matrix = [[sign(i, j) for j in range(k)] for i in range(k)]
    checks = 0
    for size in range(1, limit + 1):
        for inside in combinations(range(2 * k), size):
            xs = [i for i in inside if i < k]
            ys = {j - k for j in inside if j >= k}
            if not xs:
                continue
            for first, second in combinations(product((-1, 1), repeat=len(xs)), 2):
                def row(bits):
                    # Start with all x equal to +1.
                    return [(k if j == 0 else 0) - 2 * sum(
                        matrix[i][j] for i, b in zip(xs, bits) if b == -1)
                            for j in range(k)]
                u, v = row(first), row(second)
                diff = [a - b for a, b in zip(u, v)]
                assert sum(map(abs, diff)) >= 2 * k
                assert sum(abs(diff[j]) for j in ys) <= 2 * len(xs) * len(ys)

                def ratio(orientation):
                    y = [1 if j in ys else orientation * (1 if d >= 0 else -1)
                         for j, d in enumerate(diff)]
                    a = 1 + delta * sum(s * t for s, t in zip(u, y))
                    b = 1 + delta * sum(s * t for s, t in zip(v, y))
                    return (a / b)**2

                assert ratio(1) > lam**(2 * (limit - 1)) * ratio(-1)
                checks += 1
    return checks


def check_scale():
    # With m=2^j, positivity follows if m+5j > (16j+1)(16j+3).
    for j in range(24, 101):
        m = 2**j
        assert m + 5*j > (16*j + 1) * (16*j + 3)
        assert m**8 >= 16*m**4 and 2*m**3 > 2*m**2
        assert m >= 8*j+1


if __name__ == "__main__":
    print("positive table word checks", check_network(2, 8) + check_network(4, 32))
    print("direction collisions excluded", check_cuts(16, 512, 3))
    check_scale()
    print("77 logarithmic scale checks passed")
