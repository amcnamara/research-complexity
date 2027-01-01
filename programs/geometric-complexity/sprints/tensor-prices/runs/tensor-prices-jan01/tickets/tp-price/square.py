"""Exact checks for square.md. No floating point or optimization library."""
from fractions import Fraction
from itertools import product


def short(x, y):
    return next(((a-b) % 5 in (1, 4) for a, b in zip(x, y) if a != b), False)


def check(d, n, delta):
    words = list(product(range(5), repeat=d))
    m = len(words)
    # Project the large diagonal shares to first digits.
    admissible = [s for s in range(32)
                  if all((s >> i & 1) * (s >> ((i+1) % 5) & 1) == 0
                         for i in range(5))]
    assert max(s.bit_count() for s in admissible) == 2

    def value(x, i, y, j):
        if x == y:
            return 1 if i == j else delta
        return delta if short(x, y) else 1 / delta

    # One constant rectangle and m row-word rectangles. Replicas enter
    # only via equality. The full row split is exact on every cell.
    for x, y, i, j in product(words, words, range(2), range(2)):
        a = value(x, i, y, j)
        large = (1 / delta) if x != y and not short(x, y) else 0
        assert max(delta, large) <= a
        if (x, i) != (y, j):
            assert max(delta, large) == a

    # All shift classes, modulo replica choices. Check every cross,
    # and the diagonal partition in the square.
    seen = set()
    for shift in words:
        line = [(x, tuple((2*a+b) % 5 for a, b in zip(x, shift)))
                for x in words]
        assert seen.isdisjoint(line)
        seen.update(line)
        for (x, u), (y, v) in product(line, repeat=2):
            assert value(x, 0, y, 0) * value(u, 0, v, 0) == 1
    assert len(seen) == m*m
    lower = m*n / (2**d + m*n*delta)
    upper = m*n*n + 2*(m+1)*m*n
    assert lower**2 > upper
    print(f"{m*n} by {m*n}: c >= {lower}, c(square) <= {upper}")


if __name__ == "__main__":
    check(1, 64, Fraction(1, 32768))
    check(2, 625, Fraction(1, 15625**2))
