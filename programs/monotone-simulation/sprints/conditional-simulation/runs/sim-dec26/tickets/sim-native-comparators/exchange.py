"""Finite checks for doubled inputs and one layer of disjoint comparisons.

All exhaustive word tests below concern the comparison vector, independent
of the physical graph. The large-order tests use integer counts only.
"""
from collections import Counter
from itertools import combinations


def partitions(wires, partial):
    """Wires numbered 2i and 2i+1 have common label i."""
    if not wires:
        yield ()
        return
    a, *rest = wires
    if partial:
        for tail in partitions(rest, partial):
            yield ((a // 2,),) + tail
    for j, b in enumerate(rest):
        for tail in partitions(rest[:j] + rest[j+1:], partial):
            yield ((a // 2, b // 2),) + tail


def analyze(blocks, n):
    # Low and high comparison outputs and their respective label lists.
    outputs = []
    mates = [[] for _ in range(n)]
    for block in blocks:
        mask = sum(1 << i for i in set(block))
        if len(set(block)) == 1:
            outputs.extend([(mask, mask, mask)] * len(block))
        else:
            i, j = block
            mates[i].append(j)
            mates[j].append(i)
            outputs.extend([(mask, mask, mask), (mask, 0, 0)])
    assert len(outputs) == 2*n
    for i in range(n):
        assert sum(bool(lab & (1 << i)) for _, _, lab in outputs) == 2
    # Equivalent test: positive threshold within each output's input mask.
    c = [sum(1 << a for a, (mask, required, _) in enumerate(outputs)
             if (mask & x) and (x & required) == required) for x in range(1 << n)]
    return mates, outputs, c


def exhaustive(n, partial):
    counts = Counter()
    for blocks in partitions(list(range(2*n)), partial):
        mates, outputs, c = analyze(blocks, n)
        counts["matchings"] += 1
        counts["injective"] += len(set(c)) == len(c)
        for x, word in enumerate(c):
            assert word.bit_count() == 2*x.bit_count()
            for a, (_, _, lab) in enumerate(outputs):
                if word >> a & 1:
                    assert x & lab == lab
            for i, others in enumerate(mates):
                e = 1 << i
                if not (x & e):
                    continue
                partners = sum(1 << j for j in set(others))
                if len(others) == 2 and not (x & partners):
                    y = (x ^ e) | partners
                    assert not (word & ~c[y])
                    if len(set(others)) == 1:
                        assert word == c[y]
                        counts["same_weight_collision"] += 1
                    else:
                        assert y.bit_count() == x.bit_count() + 1
                        counts["adjacent_dominance"] += 1
                if len(others) < 2:
                    for j in range(n):
                        if x >> j & 1:
                            continue
                        y = (x ^ e) | (1 << j)
                        if y & partners != partners:
                            continue
                        dropped = word & ~c[y]
                        assert dropped
                        for a, (_, _, lab) in enumerate(outputs):
                            if dropped >> a & 1:
                                assert lab & e
                        counts["exchanges"] += 1
    return counts


def cycle_controls():
    count = 0
    for n in range(3, 15):
        cycle = [(i, (i+1) % n) for i in range(n)]
        _, _, c = analyze(cycle, n)
        # The two alternating words collide on an even cycle.
        assert len(set(c)) == (1 << n) - (n % 2 == 0)
        count += len(c)
        if n >= 6 and n % 2 == 0:
            split = cycle.copy()
            split[2], split[-1] = (2, 0), (n-1, 3)
            _, _, c = analyze(split, n)
            assert len(set(c)) == len(c)
            count += len(c)
    return count


def independent_fillers():
    # Label 0 has distinct mates 1 and 18 on a cycle. Neither mate varies.
    # Vary eight mutually nonadjacent labels. Other labels here are fixed.
    n = 19
    free = range(2, 18, 2)
    _, _, c = analyze([(i, (i+1) % n) for i in range(n)], n)
    mates = (1 << 1) | (1 << 18)
    words = [1 + sum(1 << i for i in h) for h in combinations(free, 4)]
    checked = 0
    for x in words:
        for i in free:
            if not (x >> i & 1):
                continue
            smaller = x ^ (1 << i)
            y = (smaller ^ 1) | mates
            assert y.bit_count() == x.bit_count()
            assert not (c[smaller] & ~c[y])
            for other in words:
                if other >> i & 1:
                    continue
                # Even the intersection of all high coordinates for the
                # two inputs survives the same-weight change from x to y.
                assert not (c[x] & c[other] & ~c[smaller])
                checked += 1
    return checked


def choose2(n):
    return n*(n-1)//2


def capacities():
    count = 0
    for v in range(256, 10001):
        n, k, m = choose2(v), (v+1)//2, v//3
        low, high = (n+2)//3, 2*n//3
        fixed, r = choose2(k), v*v//64
        pool = (v-k)*(k-3)
        assert fixed <= low and fixed + pool - m*m//4 >= high
        assert 10*(high-fixed) <= 9*pool
        for j in range(1, 5):
            p = (v-k-j)*(k-3)
            assert 6*r <= p
            assert r <= low-fixed <= high-fixed <= p-r
            count += 1
    return count


if __name__ == "__main__":
    for params, total in [((4, True), 764), ((5, False), 945)]:
        checks = exhaustive(*params)
        assert checks["matchings"] == total
        print(params, dict(checks))
    print("cycle words", cycle_controls())
    print("independent filler comparisons", independent_fillers())
    print("capacity cases", capacities())
