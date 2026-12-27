"""Exhaust the projection argument independently of the geometric record.
Second-half coordinates are pulled back by the permutation.
"""
from itertools import combinations, product
from math import prod


def partitions(n):
    """All partitions of n slots, labels numbered in order of first use."""
    if n == 0:
        yield ()
        return
    for prev in partitions(n-1):
        for k in range(2 + max(prev, default=-1)):
            yield prev + (k,)


def check(m=3):
    words = range(1 << m)
    sets = [S for k in range(1, len(words)+1) for S in combinations(words, k)]
    instances = promised = global_ok = sharp = 0
    for labels in partitions(2*m):
        a, b = labels[:m], labels[m:]
        blocks = range(1 + max(labels))
        split = sum(1 << i for i in range(m) if a[i] != b[i])
        F = split.bit_count()
        first = [sum(1 << i for i in range(m) if a[i] == l) for l in blocks]
        second = [sum(1 << i for i in range(m) if b[i] == l) for l in blocks]
        keep = [sum(1 << i for i in range(m) if u[i] <= v[i])
                for u, v in ((a, b), (b, a))]
        assert sum(mask.bit_count() for mask in keep) == 2*m - F
        for S in sets:
            instances += 1
            # Independent donor choices of actual first and second bits.
            mixed = {(0, 0)}
            for L, R in zip(first, second):
                pairs = {(z & L, z & R) for z in S}
                mixed = {(p | u, q | v) for p, q in mixed for u, v in pairs}
            degrees = {x: sum((x, y) in mixed for y in words) for x in S}
            K = max(degrees.values())
            assert len(S)**2 * (1 << F) <= K**2 * (1 << (2*m))
            for x in S:
                counts = [len({z & R for z in S if z & L == x & L})
                          for L, R in zip(first, second)]
                assert degrees[x] == prod(counts)
            # Test the implication in both directions using single-label switches.
            dep = all((x & L != z & L) or (x & R == z & R)
                      for x, z in combinations(S, 2) for L, R in zip(first, second))
            assert (K == 1) == dep
            if K == 1:
                promised += 1
                assert all(len({x & mask for x in S}) == len(S) for mask in keep)
                if F and len(S)**2 * (1 << F) == 1 << (2*m):
                    sharp += 1
            sound = all(x == y for x, y in mixed)
            assert sound == (len({x & split for x in S}) == 1)
            if sound:
                global_ok += 1
                assert len(S) * (1 << F) <= (1 << m)
    assert promised > global_ok and sharp > 0
    print("partition/class pairs", instances, "promised", promised,
          "global", global_ok, "tight with splits", sharp)


if __name__ == "__main__":
    check()
