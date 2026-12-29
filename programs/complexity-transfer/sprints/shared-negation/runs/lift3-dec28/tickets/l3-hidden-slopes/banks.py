"""Finite checks for signed identifications and adaptive sampling."""
from collections import Counter, defaultdict
from itertools import combinations, product


def patterns(n, used=0):
    if not n:
        yield ()
        return
    for c in range(used+1):
        for seq in patterns(n-1, max(c+1, used)):
            yield (c,) + seq


def compatible(included, bits):
    values = {}
    for c, b in zip(included, bits):
        if c in values and values[c] != b:
            return False
        values[c] = b
    return True


def prefixes():
    # Compress out the steps without a new crossing. These tests
    # deliberately ignore all constraints away from this tree.
    counts = Counter()
    n = 7
    for cls in patterns(n):
        for offsets in product((0, 1), repeat=n):
            okay = []
            for j in range(n):
                # All earlier edges have the bit, the next edge has zero.
                can = [compatible(cls[:j+1],
                                  tuple(a ^ d for d in offsets[:j]) + (offsets[j],))
                       for a in (0, 1)]
                both = all(can)
                if cls[j] in cls[:j]:
                    assert not both
                if both:
                    okay.append(len(set(cls[:j])))
                counts["steps"] += 1
            for a in range(n+1):
                assert sum(c <= a for c in okay) <= a+1
            counts["trials"] += 1
    print(dict(counts))


def trace(i, x, sample=()):
    # A shared hub, followed by a data-dependent probe.
    n = len(x)
    j = int(i == 0)
    if j in sample:
        return None
    d = (i+1+x[j]) % n
    assert i not in (j, d)
    if d in sample:
        return None
    return (x[j]+x[d]) % 3


def sampling():
    # Conditional independence of the hits at finishing positions
    # after fixing all unsampled letters. Sample size here is for
    # exhaustive testing of the identity, not for the tail estimate.
    n = 6
    total = 0
    for subset in combinations(range(n), 3):
        cases = defaultdict(Counter)
        for x in product(range(3), repeat=n):
            outside = tuple(x[i] for i in range(n) if i not in subset)
            stopped = tuple(trace(i, x, subset) for i in subset)
            cases[outside][stopped] += 1
            for i, val in zip(subset, stopped):
                if val is not None:
                    assert val == trace(i, x)
        for outside, values in cases.items():
            assert len(values) == 1
            stopped, = values
            hits = Counter(sum(y == z for y, z in zip(stopped, state))
                           for state in product(range(3), repeat=3))
            t = sum(v is not None for v in stopped)
            from math import comb
            assert hits == Counter({j: comb(t, j)*2**(t-j)*3**(3-t)
                                    for j in range(t+1)})
            total += 1
    print("conditional laws", total)


if __name__ == "__main__":
    prefixes()
    sampling()
