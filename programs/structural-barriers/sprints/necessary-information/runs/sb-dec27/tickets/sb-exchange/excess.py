"""Deterministic checks of the cyclic comparison, matching and mass bounds."""
from fractions import Fraction as F
from itertools import product


def orbit(t):
    m = 2 ** (t + 1) - 1
    k = m // 2
    # Each color indexes the labels admitting the given letter.
    axes = [[sum(1 << j for j in range(m) if (x - (j << i)) % m < k)
             for x in range(m)] for i in range(t)]
    for axis in axes:
        assert all(s.bit_count() == k for s in axis)
        for j in range(m):
            assert sum((s >> j) & 1 for s in axis) == k
    # Translating all starts normalizes the first letter to zero.
    live = {axes[0][0]}
    for i in range(1, t):
        live = {s & z for s, z in product(live, axes[i])}
        assert min(map(int.bit_count, live)) == 2 ** (t - i) - 1
    # Pulling the intervals back to any smaller or larger alphabet.
    for h in range(1, 2 * m + 2):
        for start in range(m):
            a = (start * h + m - 1) // m
            b = ((start + k) * h + m - 1) // m
            assert {(u % h) for u in range(a, b)} == {
                u for u in range(h) if (u * m // h - start) % m < k}
            assert b - a <= (k * h + m - 1) // m
    print(f"t={t}, modulus={m}, normalized tuples={m**(t-1)}, final sets={len(live)}")


def matched_pair():
    # Equality of the slice bound really can occur in just two axes.
    n = 8
    axes = [[{j for j in range(n) if (x - j * r) % n < 3}
             for x in range(n)] for r in (1, 3)]
    for a, b in (axes, axes[::-1]):
        for s in a:
            assert sorted(len(s & z) for z in b) == [1] * 7 + [2]
        assert any(len(s & z) > 2 for s in a for z in a)


def caps():
    for t in range(3, 11):
        m, k, ell = 2 ** (t+1), 2 ** t - 1, 2 ** (t-1) - 1
        assert k * k - m * ell == 1
        limit = F(1, k*k + k + 1)
        for j in range(201):
            e = limit * j / 100
            alpha = (k + e) / m
            d = k * alpha - ell
            assert (k-ell)*e < d if j < 100 else (k-ell)*e >= d
            assert (k - 1)*d + e < alpha if j < 100 else (k - 1)*d + e >= alpha
            if j == 100:
                assert (k-ell)*e == d and (k - 1)*d + e == alpha
                if t == 4:
                    assert alpha == F(113, 241)
    for j in range(1001):
        e = F(j, 125000)
        alpha = (15 + e) / 32
        d = 15 * alpha - 7
        H = e * (alpha + d) / d
        assert H <= F(72, 625)
        assert max(27*d + e, H + 25*d + e, H + F(26, 32)) < 1
    print("Mass inequalities and two-axis boundary checked.")


if __name__ == "__main__":
    for dim in (2, 3, 4, 5):
        orbit(dim)
    matched_pair()
    caps()
