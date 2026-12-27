"""Arithmetic regression for a prescribed family of three permutations.

There is one free class of m low and m high records. The second relation
traverses the matching and its return paths in the opposite direction.
Only the three fixed connector families below are used. No logical input.
"""

from collections import Counter
from itertools import permutations, product
from math import factorial, prod


def rotation(m, points):
    a = list(range(m))
    for i, j in zip(points, points[1:]+points[:1]):
        a[i] = j
    return a


def single(p):
    # The root cut lies in one cycle. Nothing should be left over.
    i = p[0]
    size = 1
    while i != 0:
        size += 1
        i = p[i]
    return size == len(p)


def exercise(m, defect):
    rho = [list(range(m)), rotation(m, [0, 1, 2]),
           rotation(m, [0, 1] if defect else [0, 1, m-1])]
    direct = sum(all(single([r[j] for j in pi]) for r in rho)
                 for pi in permutations(range(m)))
    assert (direct == 0) == defect
    # Marking of high vertex 0 is forced off by the break in every return.
    # Deterministic return paths propagate all other bits to the low side.
    total = balanced = cancelled = even_factorials = 0
    for suffix in product(range(8), repeat=m-1):
        hi = (0,)+suffix
        lo = [0]*m
        for bit, r in enumerate(rho):
            for i, dest in enumerate(r):
                lo[dest] |= hi[i] & (1 << bit)
        freq = Counter(hi)
        if Counter(lo) != freq:
            continue
        balanced += 1
        if any(t >= 2 and h.bit_count() % 2 for h, t in freq.items()):
            cancelled += 1
            continue
        even_factorials += any(h and t >= 2 for h, t in freq.items())
        # Pair equal signatures in stable rank order.
        buckets = {h: iter([j for j, a in enumerate(hi) if a == h]) for h in freq}
        pi = [next(buckets[h]) for h in lo]
        parity = 0
        for bit, r in enumerate(rho):
            marked = [i for i in range(m) if lo[i] & (1 << bit)]
            targets = [r[pi[i]] for i in marked]
            assert sorted(targets) == marked
            # Inverting the second permutation leaves inversion parity unchanged.
            parity += len(marked) + sum(u > v for j, u in enumerate(targets)
                                        for v in targets[j+1:])
        total += (-1)**parity * prod(factorial(t) for t in freq.values())
    assert direct == total
    print(m, "defect" if defect else "regular", balanced, cancelled, even_factorials, total)


if __name__ == "__main__":
    print("width case balanced odd-cancel nonzero-even-repeats exact")
    for width in range(3, 7):
        for broken in (False, True):
            exercise(width, broken)
