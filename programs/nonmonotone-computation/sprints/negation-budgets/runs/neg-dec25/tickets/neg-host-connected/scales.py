"""Integer controls for the two ways the requested blocks can fail to fit."""

from collections import Counter


def check(t, m, counts):
    N = 3 * m
    n = (9 * t * t - 48) // 13
    assert N + 1 <= 74 * n
    R = 4 * n // 24
    T = R.bit_length() - 1
    j = T - 1
    assert 2 ** (j + 1) <= R < 2 ** (j + 2)
    base = 2 ** (j - 2)
    for P in (1, 2, 16, 1024):
        for L in (N.bit_length(), 2 * N.bit_length(), N.bit_length() ** 2):
            s = 2 ** L - 2
            assert T <= L and N <= 12 * s + 6
            z = 1
            while z * T < 64 * P * L:
                z *= 2
            B = P
            while B < z * T:
                B *= 4
            assert 64 * P * L <= z * T < 128 * P * L
            assert z * T <= B < 4 * z * T
            for q in range(N.bit_length()):
                Q = 2 ** q
                b = 6 * (Q - 1) + 1
                M = 3 * b * B
                # Include the two sides of the free-slot boundary.
                for D in {1, min(M, N + 1), min(M + 1, N + 1), n, N + 1}:
                    d = min(n, D)
                    assert D <= 74 * d
                    if M >= d:
                        assert D < 681984 * P * Q * L
                        counts["slots"] += 1
                    elif z * b * B > base:
                        assert base * T < 393216 * P * P * Q * L * L
                        counts["rows"] += 1
                    else:
                        i = z.bit_length() - 1
                        assert 0 <= i <= j - 2
                        group = 2 ** (j - 2 - i)
                        assert group % B == 0 and group // B >= b
                        assert M <= d - 1
                        votes = 1024 * (M + 1) * Q
                        V = votes * (s + 4 + q + 1) + 40 * (votes + 1) ** 3 + 6
                        assert (3 * B + V).bit_length() <= 2 * B // P
                        counts["fit"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    counts = Counter()
    for t in (450, 451, 512, 999, 2 ** 16, 2 ** 24, 2 ** 32, 2 ** 48, 2 ** 64):
        for m in (17 * t * t, 17 * (t + 1) ** 2 - 1):
            check(t, m, counts)
    assert len(counts) == 3
    print(dict(counts))
