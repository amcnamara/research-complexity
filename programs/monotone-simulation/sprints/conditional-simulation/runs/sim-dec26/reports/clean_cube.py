"""Arithmetic checks for the clean-cube restriction, without testing graph instances."""

from math import comb, isqrt, lgamma, log, log2


def counts(V, u):
    k = (u + 1) // 2
    h = (V + 1) // 2 - k
    b = V - u - h
    t = isqrt(V)
    assert t <= min(h, b)
    a, r = divmod(b, t)
    same = (t - r) * comb(a, 2) + r * comb(a + 1, 2)
    J = comb(V, 2) - comb(u + h, 2) - b * t - same
    assert J == b * (h + u - t) + comb(b, 2) - same
    return k, h, t, comb(h, 2) + h * u, J


def log_count(J, a):
    return (lgamma(J + 1) - lgamma(a + 1) - lgamma(J - a + 1)) / log(2)


def rate(p):
    z = (4 * p - 1) / 3
    return -0.75 * (z * log2(z) + (1 - z) * log2(1 - z))


def replay():
    cases = rates = 0
    for V in range(64, 257):
        for u in range(2, V // 4 + 1):
            k, h, t, _, _ = counts(V, u)
            for w in range(1, u + 1):
                assert (w + h >= (V + 1) // 2) == (w >= k)
                assert max(w + h - t + j for j in range(1, t + 1)) == w + h
                cases += 1
    for u in (65, 128, 257, 512, 1025, 2048):
        for C in (128, 129):
            V = C * u
            _, _, _, F, J = counts(V, u)
            N, m = comb(V, 2), comb(u, 2)
            for j in range(17, 34):
                p = j / 50
                a = round(p * N - m / 2) - F
                lo, hi = (F + a) / N, (F + a + m) / N
                assert p - 0.001 < lo <= hi < p + 0.001 and 0 < a < J
                assert log_count(J, a) > log2(m + 1) + N * (max(
                    rate(lo), rate(hi), rate(min(hi, max(lo, 0.625)))
                ) - 0.06)
                rates += 1
    print("Clique size comparisons, sampled log counts", cases, rates)


if __name__ == "__main__":
    replay()
