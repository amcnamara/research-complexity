"""Exact controls for profile.md and counts.md on supplied data."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb


def windows():
    # Units of 1/(4d). Exercise wraps, ties, and asymmetric deviations
    # at the exact size bound and slightly above.
    count = wraps = 0
    for scale in [17, 23, 32]:
        for offset in (0, 13):
            size = 128*scale*scale + offset
            n = size - 16
            vals = [4+((17*i + i//7 + offset) % 5) for i in range(n)]
            total = sum(vals)
            width = ceil(F((4*scale-56)*n, total))
            assert 1 <= width < n and width <= 2*scale
            # Sort deviations by sign only, using scaled integer differences.
            plus, minus = [], []
            for i, x in enumerate(vals):
                (plus if n*x > total else minus).append(i)
            order = []
            dev = 0
            for _ in vals:
                if dev > 0 or not plus:
                    i = minus.pop()
                else:
                    i = plus.pop()
                order.append(i)
                dev += vals[i]*n - total
                assert abs(dev) <= 4*n
            assert dev == 0
            roll = sum(vals[i] for i in order[:width])
            aggregate = 0
            for first in range(n):
                assert abs(roll*n - width*total) <= 8*n
                assert roll + 16*4 >= 4*scale
                count += 1
                wraps += first+width > n
                aggregate += roll
                roll += vals[order[(first+width) % n]] - vals[order[first]]
            assert aggregate == width * total
            assert F(width, n)*(F(total, 4*scale)+3) <= 1-F(11, scale)
    return count, wraps


def block_tests():
    # Let the three representatives be 1, 3 and 5. The core is label 0.
    # Two labels are unused. Each input has three possible masks.
    k, r = 9, 3
    all_labels = set(range(k))
    blocks = [{1, 2}, {3, 4}, {5, 6}]
    A = {1, 3, 5}
    tests = [A, {0}, A | {7}, A | {8}]
    for block in blocks:
        tests.append(A ^ block)
    rows = adversarial = ties = 0
    for weights in [(1, 0, 0), (2, 3, 7), (1, 1 << 120, 5)]:
        masks = [(block | {0}, w) for w, block in zip(weights, blocks)]
        Y = [[sum(w for mask, w in masks if i in mask and j in mask)
              for j in range(k)] for i in range(k)]
        mass = sum(weights)
        p = [Y[i][i] for i in range(k)]
        assert sum(p) == r*mass
        for B in tests:
            assert sum(p[j] for j in B) == mass
            for i in range(k):
                assert sum(Y[i][j] for j in B) == p[i]
                for D, cap in [(B, 1), (all_labels-B, r-1)]:
                    demand = [p[j]-Y[i][j] for j in D-{i}]
                    assert min(demand, default=0) >= 0
                    assert sum(demand) == cap*(mass-p[i])
                    rows += 1
        for word in product([0, 1], repeat=k):
            W = {i for i in range(k) if word[i]}
            W1 = {0} & W
            W1.update(min(B) for B in blocks if B & W)

            def loss(V):
                return mass - sum(p[i] for i in V) + sum(Y[i][j] for i, j in combinations(V, 2))

            assert 0 <= loss(W1) <= loss(W)
            ties += (loss(W) == 0)

    # Every pure 3-mask outside the three allowed ones violates a chosen
    # constant-count condition. This does not enumerate fractional arrays.
    for s in combinations(range(k), r):
        mask = set(s)
        if mask in [B | {0} for B in blocks]:
            continue
        assert any(len(B & mask) != 1 for B in tests)
        adversarial += 1
    return rows, adversarial, ties


def thinning():
    comparisons = 0
    for n in range(2, 141):
        for b in range(2, 10):
            for h in range(1, min(17, n)):
                if n <= 2*b*h:
                    assert comb(n, h) <= (6*b)**h
                else:
                    m = (n+b-1)//b
                    assert comb(m, h)*(2*b)**h >= comb(n, h)
                comparisons += 1
    return comparisons


if __name__ == "__main__":
    print("cyclic windows and wraps", windows())
    print("conditional sums, excluded masks, ties", block_tests())
    print("cover fractions", thinning())
