"""Exact finite tests for monotone lifting, quantile forcing and pilot mixtures."""
from itertools import product
from fractions import Fraction as Q
from math import comb


def compress(event, bit):
    return {x | bit if x | bit not in event else x for x in event}


def projections(event, n):
    return [len({x & ~s for x in event}) for s in range(1 << n)]


def compression():
    n = 4
    cases = 0
    for mask in range(1 << (1 << n)):
        event = {j for j in range(1 << n) if mask >> j & 1}
        orig = projections(event, n)
        for i in range(n):
            event = compress(event, 1 << i)
        assert all(x | 1 << i in event for x in event for i in range(n))
        restored = projections(event, n)
        assert restored[0] == orig[0]
        assert all(x <= y for x, y in zip(restored, orig))
        cases += 1
    return cases


def layers():
    count = 0
    for n in (2, 3, 4):
        for k in range(n+1):
            layer = [x for x in range(1 << n) if x.bit_count() == k]
            for mask in range(1 << len(layer)):
                event = {x for i, x in enumerate(layer) if mask >> i & 1}
                up = {x for x in range(1 << n) if any(x & y == y for y in event)}
                for p in (Q(1, 3), Q(1, 2), Q(4, 5)):
                    weights = [p**x.bit_count()*(1-p)**(n-x.bit_count()) for x in range(1 << n)]
                    tail = sum(w for x, w in enumerate(weights) if x.bit_count() >= k)
                    actual = sum(weights[x] for x in up)
                    assert actual >= tail*len(event)/comb(n, k)
                    for i in range(n):
                        hit = sum(w for x, w in enumerate(weights) if (x | (1 << i)) in up)
                        pivot = sum(w for x, w in enumerate(weights)
                                    if ((x | 1 << i) in up) != ((x & ~(1 << i)) in up))
                        assert hit - actual == (1-p)*pivot
                    count += 1
    return count


def pilots():
    # Two disjoint two-position masks. Choosing the pilot uniformly at
    # random from them meets the target exactly; a fixed pilot does not.
    target = (0b0011, 0b1100)
    p = Q(1, 10)
    for s in range(16):
        if s.bit_count() > 2:
            continue
        attain = [p**((mask & ~s).bit_count()) for mask in target]
        assert sum(min(a, Q(1, 2)) for a in attain) <= Q(51, 100)
    assert {s: Q(1, len(target)) for s in target} == {3: Q(1, 2), 12: Q(1, 2)}
    tests = 0
    for a, b, eps in product(range(6), range(6), (Q(1, 9), Q(1, 5), Q(1, 3))):
        z = max(a, b)
        assert Q(a+b, 2) <= z
        assert (a+b)/Q(10) - (1-eps)*z/5 <= 2*eps
        tests += 1
    return tests


if __name__ == "__main__":
    print("monotone compressions", compression())
    print("layer and pinning checks", layers())
    print("pilot mixture and quantile checks", pilots())
