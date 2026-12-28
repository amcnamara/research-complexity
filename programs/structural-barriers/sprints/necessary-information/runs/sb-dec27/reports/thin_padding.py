"""Exact controls for thin_padding.md. Run with Python 3, standard library."""
from fractions import Fraction as F
from itertools import product


def masks(d):
    s = d
    while True:
        yield s
        if not s:
            return
        s = (s - 1) & d


def law(d, r):
    return [(s, r ** s.bit_count() * (1 - r) ** (d ^ s).bit_count())
            for s in masks(d)]


def biased(n, r):
    """Exhaust all sign readers, then select by their outside sum."""
    full = (1 << n) - 1
    menu = list(product((-1, 1), repeat=1 << n))
    coords = [1 << i for i in range(n)]
    laws = {d: law(d, r) for d in masks(full)}
    winners = set()
    tests = 0
    for d, dist in laws.items():
        assert sum(p for s, p in dist) == 1
        best = -1
        for j, f in enumerate(menu):
            inside = outside = omitted = 0
            for i in coords:
                delta = sum(p * (f[s | i] - f[s & ~i]) for s, p in dist)
                if d & i:
                    cov = sum(p * f[s] * (int(bool(s & i)) - r) for s, p in dist)
                    assert cov == r * (1-r) * delta
                    inside += delta**2
                else:
                    outside += delta**2
                # For the two masks B,C, sum the product as a product of sums.
                single = sum(p * (f[(d & b) | i] - f[(d & b) & ~i])
                             for b, p in laws[full] if not b & i)
                assert single == (1-r) * delta
                omitted += (-1 if d & i else 1) * single**2
            assert r * (1-r) * inside <= 1
            assert omitted == (1-r)**2 * (outside-inside)
            if outside > best:
                best, winner = outside, j
            tests += 1
        winners.add(winner)
    assert len(winners) > 1
    return tests, len(winners)


def filter_test():
    """One positive and two negative points, four buckets per test."""
    counts = [0, 0]
    maps = list(product(range(4), repeat=3))
    for f, g in product(maps, repeat=2):
        passed = {j for j in range(3) if (f[j], g[j]) == (f[0], g[0])}
        assert 0 in passed
        for size in (1, 2):
            counts[size-1] += bool(passed & set(range(1, size+1)))
    assert counts == [256, 496]
    assert F(counts[1], len(maps)**2) <= F(1, 8)
    return len(maps)**2, counts


def margins():
    # Upper bound ln 2 by 1. Conditioning multiplies by at most three.
    assert 3**2 * 16**2 * 2 < 262144
    assert (1 - F(1, 16))/3 - F(1, 16) == F(1, 4)
    assert F(2, 65536) < F(1, 128)**2
    assert F(2 * 256, 65536) < F(1, 8)**2
    assert F(1, 128) + F(1, 8) < F(1, 4)
    assert F(1, 65536) < F(1, 128)
    assert F(11, 8) + F(256, 65536) - F(256, 128) < -F(1, 2)
    assert 4096 * F(1, 2**64) < 1
    assert 96 * F(1, 2**192) + F(1, 2**64) < F(1, 64)
    assert 2**128 > 64 and 2**255 > 6
    assert F(1, 128) + F(3, 32) + 3 * F(1, 64) < F(1, 4)


if __name__ == "__main__":
    for rate in (F(1, 64), F(1, 5), F(1, 2)):
        print("rate, decoder/subset pairs and distinct maximizing choices",
              rate, *biased(3, rate))
    print("filter pairs and false positives", *filter_test())
    margins()
    print("scalar margins passed")
