"""Finite boundary checks for Caps.lean and the sparse log-width test."""
from math import comb, isqrt


def widths():
    rows = 0
    # A toy exponent pair only tests integer rounding in (5).
    # No specific matching lower-bound constant is being estimated.
    for log_n in range(8, 65):
        n = 2**log_n
        for bits in (0, 1, 3, 7):
            cutoff = (3 * bits * log_n) + 3
            for d in (1, 2, 3, cutoff - 1, cutoff, cutoff + 1, n // 4):
                if d > n // 4:
                    continue
                r = (d - 1) // 3
                assert (r <= bits * log_n) == (d <= cutoff)
                assert n // 2 + 3 * r < n // 2 + d
                rows += 1
    return rows


def packed():
    rows = 0
    for r in range(1, 20):
        for m in range(r, 3 * r + 1):
            for q in range(10):
                blocks = 6 * (2**q - 1)
                for d in (1, m, m + 1, (blocks + 1) * m, (blocks + 1) * m + 1):
                    t = (d - 1) // m
                    assert t * m + 1 <= d <= (t + 1) * m
                    if t <= blocks:
                        assert d <= 18 * 2**q * r
                    else:
                        assert d > (blocks + 1) * m
                    rows += 1
    return rows


def inner_graph():
    rows = 0
    for bit in range(10, 77):
        for v in (2**bit - 1, 2**bit, 2**bit + 1):
            k, n = (v + 1) // 2, comb(v, 2)
            for ambient in (n, 8 * v**2, 8 * (v + 1)**2 - 1):
                for d in (v // 64 + 1, ambient // 3, ambient):
                    z = isqrt(d) // 512
                    ell = (z + 1) // 2
                    if ell < 2:
                        continue
                    assert 64 * z <= v
                    size = comb(z, 2)
                    assert size + 1 <= d
                    forced = k - ell
                    base = comb(forced, 2) + z * forced
                    free = (v - z - forced) * forced
                    assert 3 * (base + size) <= n
                    assert 3 * (base + free) >= 2 * n
                    assert forced + 1 < k
                    rows += 1
    return rows


if __name__ == "__main__":
    print("width tests", widths(), "block tests", packed(), "graph tests", inner_graph())
