"""Exact checks of the channel inequalities in channel.md. No logarithm rounding."""
from fractions import Fraction as F
from itertools import product
from math import lcm

beta = F(2705, 10000)
error = F(1036, 10000)
bound = F(1579, 10000)


def check_mean(terms, target):
    """Sum p log_2(ratio) < target by clearing denominators."""
    common = lcm(target.denominator, *(p.denominator for p, _ in terms))
    lhs = F(1)
    for p, ratio in terms:
        assert F(1, 2) <= ratio <= 3
        lhs *= ratio ** int(common * p)
    assert lhs < 2 ** int(common * target)


def check_minority():
    for x, y, z in product((0, 1), repeat=3):
        count = x + y + z
        one = (0, beta, 1 - beta, 1)[count]
        ref = (error, F(1, 2), 1 - error)[y + z]
        check_mean([(p, p / r) for p, r in ((one, ref), (1 - one, 1 - ref)) if p],
                   bound)
    assert 1 / bound > F(633, 100)
    assert F(1, 2) / bound > F(316, 100)


def check_weighted():
    for steps in range(2, 22, 2):
        for j in range(steps // 2 + 1):
            w = F(j, steps)
            for x, y, z in product((0, 1), repeat=3):
                for k in range(steps - j + 1):
                    u = F(k, steps)
                    base = (u * y + (1 - w - u) * z) / (1 - w)
                    assert (1 - 2*w)*base + 2*w*(base+x)/2 == w*x + (1-w)*base
    # In the active part the geometric mean of P/Q is 5/4 for either input.
    assert F(1) / F(4, 5) == F(5, 4)
    assert (F(1, 2) / F(4, 5)) * (F(1, 2) / F(1, 5)) == F(5, 4)**2
    check_mean([(F(1), F(5, 4))], F(10000, 31062))


if __name__ == "__main__":
    check_minority()
    check_weighted()
    print("All eight minority cases < 0.1579, reciprocal > 6.33")
    print("Weighted mixtures through denominator 20, reciprocal price > 3.1062")
