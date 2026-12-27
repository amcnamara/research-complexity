"""Finite checks for extracting span windows with unrestricted prefix nodes.

A copy of the example predicate accepts an enabled spanning column, or a
pair whose sum is the target. A separate check tests the direct sum.
"""
from collections import Counter
from itertools import combinations, product
from random import Random


def possible(columns, word):
    sums = {0}
    for i, col in enumerate(columns):
        if word >> i & 1:
            sums |= {x ^ col for x in sums}
    return sums


def check_sum():
    count = 0
    for n in range(1, 4):
        for cols in product(range(4), repeat=n):
            target = 3
            f = [target in possible(cols, w) for w in range(1 << n)]
            for copies in (1, 2, 3):
                direct = [a << (2 * i) for i in range(copies) for a in cols]
                flags = [(target << (2 * i)) | (1 << (2 * copies))
                         for i in range(copies)]
                goal = 1 << (2 * copies)
                for x in range(1 << (n * copies)):
                    enabled = x | (((1 << copies) - 1) << (n * copies))
                    actual = goal in possible(direct + flags, enabled)
                    assert actual == any(f[(x >> (i * n)) & ((1 << n) - 1)]
                                         for i in range(copies))
                    count += 1
    return count


def split(a, b):
    """Integer threshold of the first differing binary digit."""
    assert a < b
    shift = (a ^ b).bit_length() - 1
    return (b >> shift) << shift


def check_window(n, k, lo, hi, exceptional, code, stats):
    # Each change of a regular node tests a threshold of total weight.
    last = (1 << k) - 1
    b = len(exceptional)
    m = last * (hi - lo) + (b + 1) * n
    source = [x for x in range(1 << n) if lo <= x.bit_count() <= hi]
    yes = {x for x in source if x & 1 or x & 6 == 6}
    spent = set()
    shifts = Counter()
    saved = i = u = 0
    while True:
        assert u + n <= m and i <= b
        base = saved | (((1 << u) - 1) << (n * (b + 1)))

        def anchor(r):
            return code(base | (((1 << (u + r)) - 1) << (n * (b + 1))))

        a = anchor(lo)
        if a < anchor(hi):
            mark = a + 1
            shifts[mark] += 1
            assert shifts[mark] <= hi - lo
            stats["ordinary shift"] += 1
            u += 1
            continue
        for x in source:
            value = code(base | (x << (n * i)))
            assert anchor(x.bit_count()) == a
            if x in yes and value < a:
                mark = split(value, a)
                assert anchor(0) < mark <= anchor(x.bit_count())
                u += x.bit_count()
                stats["positive advance"] += 1
                break
            if x not in yes and value > a:
                mark = split(a, value)
                assert anchor(0) < mark <= value
                saved |= x << (n * i)
                i += 1
                stats["negative saved"] += 1
                break
        else:
            for x in source:
                value = code(base | (x << (n * i)))
                assert (value > a or (value == a and x in yes)) == (x in yes)
            stats["windows"] += 1
            return
        assert mark in exceptional and mark not in spent
        spent.add(mark)


def check_nodes():
    rng = Random(180342)
    stats = Counter()
    # At any prefix use a monotone, possibly unrelated test. Prefixes are
    # indexed by the integer boundary between their two children.
    for k in range(1, 5):
        last = (1 << k) - 1
        for n in (2, 3, 4):
            for lo, hi in combinations(range(n + 2), 2):
                hi -= 1
                for _ in range(48):
                    b = rng.randrange(last + 1)
                    exceptions = set(rng.sample(range(1, last + 1), b))
                    m = last * (hi - lo) + (b + 1) * n
                    full = (1 << (m + (b + 1) * n)) - 1
                    tests = {}
                    for mark in range(1, last + 1):
                        mask = rng.randrange(full + 1) if mark in exceptions else full
                        tests[mark] = mask, rng.randrange(mask.bit_count() + 2)

                    def code(x):
                        value = 0
                        for pos in reversed(range(k)):
                            bit = 1 << pos
                            mask, threshold = tests[value + bit]
                            if (mask & x).bit_count() >= threshold:
                                value |= bit
                        return value

                    check_window(n, k, lo, hi, exceptions, code, stats)
    assert all(stats[name] for name in ("negative saved", "positive advance",
                                       "ordinary shift", "windows"))
    return dict(stats)


if __name__ == "__main__":
    print("Direct sums", check_sum())
    print("Prefix tests", check_nodes())
