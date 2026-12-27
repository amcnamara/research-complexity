"""Audit arithmetic only. A finite spectrum is an input, not a graph model."""
from bisect import bisect_left
from itertools import product
from math import isqrt


def half(c, d, j):
    return c * ((j + 2)**d + 2*(j + 2))**2


def window(points, n, w):
    p = bisect_left(points, n)
    return p < len(points) and points[p] <= n + w


def doubling():
    # All subsets of the 15 words of lengths 0 through 3.
    pairs = [(h, x) for h in range(4) for x in range(1 << h)]
    checks = 0
    for c, d in [(1, 1), (7, 4)]:
        starts = [half(c, d, (1 << (3*h)) + x) for h, x in pairs]
        assert all(x < y for x, y in zip(starts, starts[1:]))
        for mask in range(1 << len(pairs)):
            points = [2*a for i, a in enumerate(starts) if mask >> i & 1]
            for h in range(4):
                offset = (1 << h) - 1
                answer = None
                first = None
                for x in range(1 << h):
                    i = offset + x
                    if mask >> i & 1 and first is None:
                        first = x
                    if window(points, starts[i], starts[i]) and answer is None:
                        answer = x
                    assert answer == first
                    checks += 1
    # Without length spacing, the preceding length leaks into an empty slice.
    for d in (1, 4):
        a = half(1, d, 16)
        assert window([2 * half(1, d, 15)], a, a)
        assert not window([2 * half(1, d, 15)], a+1, 0)
    return checks


def endpoints():
    # Extremal witnesses for a suffix and the following prefix.
    total = 0
    for n in range(1, 8):
        split = 1 << n.bit_length()
        xs = range(split//2, 2*split)
        for mask in range(1 << len(xs)):
            pts = [x for i, x in enumerate(xs) if mask >> i & 1]
            i = bisect_left(pts, split)
            suffix = i > 0 and pts[i-1] >= n
            prefix = i < len(pts) and pts[i] <= 2*n
            assert (suffix or prefix) == window(pts, n, n)
            total += 1
    return total


def short():
    total = 0
    for c, r, k, j in product((1, 19), (2, 4, 8), (1, 4, 23), range(1, 501)):
        z = j+2
        if z <= 2*k:
            continue
        g = 2*half(c, r, j)
        after = 2*half(c, r, j+1)
        gap = after-g
        # Largest admissible width, with no floating-point rounding.
        t = k**r * g**(r-1)
        p = r
        while p > 1:
            t = isqrt(t)
            p //= 2
        assert t**r <= k**r*g**(r-1) < (t+1)**r
        assert 2*z*t < g <= 2*z*gap
        assert window([g], g, t)
        assert not window([after], g, t)
        assert not window([after], g, gap-1)
        assert window([after], g, gap)
        total += 1
    return total


if __name__ == "__main__":
    print("prefixes", doubling())
    print("two bands", endpoints())
    print("short", short())
