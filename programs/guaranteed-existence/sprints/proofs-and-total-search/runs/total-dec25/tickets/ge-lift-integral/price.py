"""Exact checks of (27)–(29) for the coefficient identities and the price cases."""

from fractions import Fraction as F
from math import comb
from itertools import product


def central(n):
    return F(comb(n, n // 2), 2**n)


def parameters(n):
    b = central(n)
    c = central(2 * n)
    H = F(9, 16)
    e = F(1, 100)
    P = (F(3, 16), F(3, 16), F(1, 16))
    D = 4 * H * b * b
    C = [x / H for x in P]
    R = [4 * p * t / D for p, t in zip(P, (b, b, c), strict=True)]
    z = max(1 / r for r in R)
    inv = F(1, comb(n, n // 2) ** 2)
    assert 0 < inv <= z and z == 9 * b * b / c
    assert b * b <= F(1, n) and c * c >= F(1, 4 * n)
    assert min(u / (D * r) for u, r in zip(C, R, strict=True)) == 1 / (4 * H * b)
    G = sum((1 + u) * p / (D * r) for p, u, r in zip(P, C, R, strict=True)) + e / (
        4 * H * b
    )
    assert G == 2 / (3 * b) + 5 / (18 * c) + 1 / (225 * b)
    assert G > 0


def grid():
    checked = 0
    for z in (F(1, 64), F(1, 200), F(1, 2048)):
        for inv in (F(0), z / 4, z):
            for B in (
                F(0),
                F(1, 2),
                F(1),
                F(2),
                1 / (8 * z),
                1 / (4 * z),
                1 / z,
                6 / z,
            ):
                for e in (1, F(3, 4), F(1, 4), F(0), -z, -B / 2, -B, 3 * z, 6 * z):
                    A = B + e
                    if A < 0:
                        continue
                    for p, q in product(range(10), repeat=2):
                        if p + q > 9:
                            continue
                        parts = [B * F(j, 9) for j in (p, q, 9 - p - q)]
                        if A * A - sum(v * v for v in parts) > 1 + 2 * inv * A:
                            continue
                        extra = 2 * z * B
                        if B >= 1 / (8 * z):
                            r = B - max(parts)
                            assert B * r <= 2 * B * max(0, -e) + 1 + 2 * inv * A
                            extra = min(extra, 1 + z * (3 * r + max(-e, 0)))
                        assert e + (1 - 8 * z) * extra <= 1 + 2 * inv
                        checked += 1
    return checked


if __name__ == "__main__":
    # Check the algebra at small n separately. The price proof assumes
    # z <= 1/64 only eventually. From b_n^2 <= 1/n and
    # b_{2n} >= 1/(2 sqrt(n)), z <= 18/sqrt(n).
    for n in range(2, 258):
        parameters(n)
    assert (18 * 64) ** 2 <= 2**21
    print("Exact coefficient identities", 256)
    print("Scalar cases", grid())
