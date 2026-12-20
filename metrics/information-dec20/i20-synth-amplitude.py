"""Exact checks for the signed-vs-canonical amplitude example, standard library."""

from fractions import Fraction
from math import comb


def raw_level(m: int, d: int) -> Fraction:
    """Walsh coefficient of the absolute sum before dividing by sqrt(m)."""
    return Fraction(
        sum(
            (-1) ** i * comb(d, i) * comb(m - d, j) * abs(m - 2 * (i + j))
            for i in range(d + 1)
            for j in range(m - d + 1)
        ),
        2**m,
    )


def via_hinge(l: int) -> Fraction:
    m = 4 * l + 1
    prob = Fraction(comb(m - 2, 2 * l), 2 ** (m - 2))
    return prob * Fraction((-1) ** (l - 1) * comb(2*l - 1, l - 1),
                           comb(m - 2, 2*l - 2))


def transform(a: list[int]) -> None:
    """Unnormalized Walsh transform."""
    stride = 1
    while stride < len(a):
        for base in range(0, len(a), 2 * stride):
            for i in range(base, base + stride):
                x, y = a[i], a[i + stride]
                a[i], a[i + stride] = x + y, x - y
        stride *= 2


def full_check(m: int) -> None:
    signed = [m - 2 * i.bit_count() for i in range(2**m)]
    assert min(abs(s) for s in signed) == 1
    absolute = list(map(abs, signed))
    squared = [s*s for s in signed]
    assert sum(squared) == m * 2**m
    for a in signed, absolute, squared:
        transform(a)
    raw = [raw_level(m, d) * 2**m for d in range(m + 1)]
    for i in range(2**m):
        d = i.bit_count()
        assert signed[i] == 2**m * (d == 1)
        assert absolute[i] == raw[d]
        assert squared[i] == 2**m * (m * (d == 0) + 2 * (d == 2))
    assert sum(s*s for s in absolute) == m * 2**(2*m)


if __name__ == "__main__":
    for l in range(1, 41):
        m = 4*l + 1
        u = via_hinge(l)
        assert u == raw_level(m, 2*l)
        L = comb(m, 2*l)
        W = L * u**2 / m
        assert m**5 * W**2 > 1
        if m >= 9:
            assert L**2 >= 4 * 2**m
        if m <= 17:
            full_check(m)
    print("40 center-level identities m=5..161 step 4, exact arithmetic.")
    print("All Walsh coefficients of signed, absolute and squared sums at m=5,9,13,17.")
