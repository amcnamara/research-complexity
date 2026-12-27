"""Arithmetic on easy spectra. No graphs, clocks or general machines are simulated."""

from math import isqrt


def square_root(n, c):
    """Return a positive root of n/(2c), or zero outside the image."""
    q, rem = divmod(n, 2 * c)
    r = isqrt(q)
    return r if rem == 0 and r * r == q else 0


def size(j, c, d):
    return 2 * c * (2 * j + 4 + (j + 2) ** d) ** 2


def index(n, c, d):
    """Invert the exact image by root extraction and monotone search."""
    r = square_root(n, c)
    lo, hi = 1, r
    while lo <= hi:
        mid = (lo + hi) // 2
        trial = 2 * mid + 4 + (mid + 2) ** d
        if trial == r:
            return mid
        if trial < r:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def same_blocks(j):
    bits = bin(j)[3:]
    mid = len(bits) // 2
    return bits[:mid] == bits[mid:]


def raw(c, h):
    m = 1 << h
    step = (2 * c) & -(2 * c)
    modulus = step * m
    groups = {}
    for i in range(m // 8):
        r = m + 1 + 4 * i
        n = 2 * c * r * r
        groups.setdefault(n.bit_length(), []).append(divmod(n, modulus))
    rows = max(groups.values(), key=len)
    assert 24 * len(rows) >= m
    for i, (prefix, _) in enumerate(rows):
        for j, (_, suffix) in enumerate(rows):
            n = prefix * modulus + suffix
            assert n % (2 * step) == step
            assert bool(square_root(n, c)) == (i == j)
    return len(rows) ** 2


def decoded(c, d, width):
    m = 1 << width
    for x in range(m):
        for y in range(m):
            j = (m + x) * m + y
            n = size(j, c, d)
            assert index(n, c, d) == j
            assert same_blocks(j) == (x == y)
            assert index(n + 1, c, d) is None
            assert index(n - 2 * c, c, d) is None
            assert index(n + 2 * c, c, d) is None
    return m * m


if __name__ == "__main__":
    scales = (1, 2, 3, 32, 99, 275)
    degrees = (1, 2, 5)
    for c in scales:
        assert square_root(0, c) == 0 and square_root(2 * c, c) == 1
        for d in degrees:
            assert index(0, c, d) is None and index(size(0, c, d), c, d) is None
            for j in (2, 3, 8, 15, 1 << 80):
                assert same_blocks(j) == (j == 1 << 80)
                assert index(size(j, c, d), c, d) == j
    print("Raw matrix entries", sum(raw(c, h) for c in scales for h in range(3, 12)))
    print("Decoded matrix entries", sum(
        decoded(c, d, w) for c in scales for d in degrees for w in range(7)
    ))
