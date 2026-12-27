"""Reproduce the hidden-symbol comparison and the independent probe calculation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def views():
    # Three slots, three labels, two-bit outputs. The base cancels. Vary
    # one output row. Check all kernel vectors for both allowed exemptions.
    size = 0
    for exempt in [1, 2]:
        labels = [j for j in range(3) if j not in range(exempt)]
        normals = [sum(1 << (3 * v + j) for j in labels) for v in range(3)]
        for u, mask in enumerate(normals):
            domain = [z for z in range(512) if (z & mask).bit_count() % 2 == 0]
            assert len(domain) == 256
            # A difference word represents every pair of input arrays.
            for a in product(range(4), repeat=3):
                def evaluate(z):
                    value = 0
                    for jump, normal in zip(a, normals):
                        if (z & normal).bit_count() % 2:
                            value ^= jump
                    return value

                assert all(evaluate(1 << (3 * v)) == 0 for v in range(3))
                assert (not any(map(evaluate, domain))) == all(
                    a[v] == 0 for v in range(3) if v != u
                )
                size += 1
    print("restriction differences", size)


def check_scores():
    # Exhaust all labelled four-message maps on three binary coordinates.
    # Scale f - 4Tf/3 by 18, then each conditional mean by another 2.
    best = 0
    for labels in product(range(4), repeat=8):
        total = positive = square = 0
        for m in set(labels):
            f = [int(label == m) for label in labels]
            h = [18 * f[a] - 4 * sum(f[a] + f[a ^ j] for j in (1, 2, 4))
                 for a in range(8)]
            for j in (1, 2, 4):
                for a in range(8):
                    score = h[a] + h[a ^ j]
                    total += score
                    positive += max(0, score)
                    square += score * score
        assert total == -36 * 24 // 3
        assert 9 * square <= 36**2 * 24
        assert 6 * positive <= 36 * 24
        best = max(best, positive)
    print("four-message maps", 4**8, "best weighted difference", F(best, 36 * 24))
    # Check the strict contradiction at the threshold of the large example.
    e = F(1, 128) + F(127, 128**2)
    assert F(2, 3) - F(4, 3) * (F(1, 3) + 2 * e / 3) > F(5, 24)
    assert 5 < F(9, 4)**2


def probes():
    # Rank one. The proposal differs on a single visible input bit.
    law = Counter()
    for z, functional in product(range(8), range(4)):
        usable = int(not z & 1)
        mismatch = usable * (z >> 1 & 1) * (functional & 1)
        law[usable, mismatch] += 1
    assert law == {(0, 0): 16, (1, 0): 12, (1, 1): 4}

    keep = [0, 0, F(61, 64), 1, 1]
    true, false = [sum(F(comb(4, k), 16) * keep[k] * pass_rate**k
                       for k in range(5)) for pass_rate in [F(1), F(3, 4)]]
    assert true == F(343, 512) and false == F(2673, 8192)
    assert true > F(2, 3) and false < F(1, 3)
    # Allocate acceptance first to the largest usable count.
    need, cost = F(2, 3), F(0)
    for k in reversed(range(4)):
        mass = min(need, F(comb(3, k), 8))
        cost += mass * F(3, 4)**k
        need -= mass
    assert not need and cost == F(199, 512) > F(1, 3)
    print("true, false, three-probe floor", true, false, cost)


if __name__ == "__main__":
    views()
    check_scores()
    probes()
