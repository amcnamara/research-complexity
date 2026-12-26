"""Enumerate restricted summary uses and the coarsening of short parts."""
from itertools import combinations_with_replacement, product
from fractions import Fraction as F


def influences():
    # Increasing functions on three bits. For each pair of answers
    # and restriction count distinct free deletions changing the pair.
    bits = [1, 2, 4]
    tables = [t for t in product(range(2), repeat=8)
              if all(t[x] <= t[x | i] for x in range(8) for i in bits)]
    assert len(tables) == 20
    checked = 0
    for t, u in combinations_with_replacement(tables, 2):
        for setting in product((-1, 0, 1), repeat=3):
            free = [i for i, v in zip(bits, setting) if v < 0]
            words = [x for x in range(8)
                     if all(v < 0 or bool(i & x) == v for i, v in zip(bits, setting))]
            pivots = 0
            for x in words:
                pivots += sum(bool(x & i) and (t[x], u[x]) != (t[x-i], u[x-i])
                              for i in free)
            assert pivots**2 <= 4*len(free)*len(words)**2
            checked += 1
    return checked


def partitions(n, lower=1):
    if n == 0:
        yield ()
    for i in range(lower, n+1):
        for rest in partitions(n-i, i):
            yield (i,)+rest


def merge():
    checked = 0
    for parts in partitions(16):
        for cutoff in range(1, 10):
            merged = [[i] for i, s in enumerate(parts) if s >= cutoff]
            pending = []
            size = 0
            for i, s in enumerate(parts):
                if s < cutoff:
                    pending.append(i)
                    size += s
                    if size >= cutoff:
                        merged.append(pending)
                        pending = []
                        size = 0
            big = merged[-1][0] if parts[merged[-1][0]] >= cutoff else None
            merged[-1] += pending
            assert sorted(i for B in merged for i in B) == list(range(len(parts)))
            exceptional = []
            for B in merged:
                total = sum(parts[i] for i in B)
                assert cutoff <= total
                if total > min(parts[i] for i in B)+3*cutoff:
                    assert big is not None and big in B
                    exceptional.append(B)
                    assert total <= parts[big]+cutoff
            assert len(exceptional) <= 1
            checked += 1
    return checked


def exponents():
    for i in range(1000):
        a = F(i, 6000)
        d = (F(1, 2)-3*a)/8
        t = a+d
        s = 2*t+4*d
        assert F(1, 2)-t-s == d > 0
        assert F(1, 2)+t+(1-s)/2 == 1-2*d
        assert s > d
    return 1000


if __name__ == "__main__":
    print("restricted pairs, coarsenings, exponent choices")
    print(influences(), merge(), exponents())
