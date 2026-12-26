"""Exact checks for the transcript calculation. No large seed or solver."""
from collections import Counter
from itertools import combinations
from math import comb, perm


def words(m, v):
    return [sum(1 << i for i in group) for group in combinations(range(m), v)]


def read(x, m, y, stop):
    """Adaptive positions, then a batch chosen without reading its entries."""
    u = 0
    for j in range(3):
        free = [i for i in range(m) if not (u >> i & 1)]
        i = free[(j * 5 + (u & x)) % len(free)]
        u |= 1 << i
        if (u & y).bit_count() >= stop:
            return u, u & x, True
    free = [i for i in range(m) if not (u >> i & 1)]
    j = ((u & x) * 7 + 1) % len(free)
    for i in (free[j], free[(j + 1) % len(free)]):
        u |= 1 << i
    return u, u & x, False


def experiment(m, v, k):
    assert m <= 8 * (v - k)
    ns = words(m, v)
    total = Counter()
    def full_prefix(x):
        mask = 0
        for j in range(3):
            free = [i for i in range(m) if not (mask >> i & 1)]
            mask |= 1 << free[(j * 5 + (mask & x)) % len(free)]
        return mask
    prefixes = {x: full_prefix(x) for x in ns}
    for length in range(1, k + 1):
        for y in words(m, length):
            denom = comb(m - length, v - length)
            for stop in (1, 2, k + 1):
                unplanted = Counter()
                planted = Counter()
                for x in ns:
                    cell = read(x, m, y, stop)
                    unplanted[cell] += 1
                    if x & y == y:
                        planted[cell] += 1
                    # Stopping at R hits is determined by the first three probes.
                    assert cell[2] == ((prefixes[x] & y).bit_count() >= stop)
                assert sum(planted.values()) == denom
                for cell, count in unplanted.items():
                    mask, ones, stopped = cell
                    q, b = mask.bit_count(), ones.bit_count()
                    t = (mask & y).bit_count()
                    d = length - t
                    a = m - q - k
                    assert a > 0
                    assert count == comb(m - q, v - b)
                    if stopped:
                        total["stopped"] += 1
                        assert t == stop and q <= 3
                    else:
                        total["batch"] += 1
                        assert q == 5
                    # A trace hit and agreement on the prefix permit a completion
                    # precisely when the remaining cardinality fits.
                    conflict = mask & y & ~ones
                    fits = not conflict and d <= v - b <= m - q
                    assert (planted[cell] > 0) == fits
                    if conflict:
                        total["conflicts"] += 1
                        continue
                    num = perm(v - b, d) * perm(m, length)
                    den = perm(m - q, d) * perm(v, length)
                    assert planted[cell] * len(ns) * den == count * denom * num
                    assert num * a**d <= 8**t * m**d * den
                    total["ratios"] += 1
                total["partitions"] += 1
    return total


if __name__ == "__main__":
    print(dict(experiment(12, 5, 3)))
