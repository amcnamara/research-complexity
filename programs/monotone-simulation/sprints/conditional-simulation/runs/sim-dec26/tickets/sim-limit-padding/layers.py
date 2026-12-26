"""Finite controls for the weight and spare-edge arguments. No external dependencies."""
from itertools import combinations, product
from math import comb


def capacities():
    # Stronger bounds than needed. More genuine parts or extra vertices
    # only worsen the following extremal counts.
    count = 0
    for v in range(100, 10_001):
        k = (v + 1) // 2
        n = comb(v, 2)
        cap = v // 50
        assert 3 * (comb(k + cap, 2) + cap) <= n
        assert 3 * (comb(k - cap, 2) + (v - k - cap) * (k - 2)) >= 2 * n
        # Test both ends of each order's K3 input range.
        for length in (8 * v * v, 8 * (v + 1) ** 2 - 1):
            assert 16 * n <= length
            for child in (1, n):
                first = child + n
                last = child + length - (2 * child + n)
                assert 3 * first <= length and 3 * last >= 2 * length
        count += 1
    return count


def labels():
    # None is an extra vertex, every numeric label a genuine part.
    # Work in the most permissive edge relation respecting the omissions.
    count = 0
    for k in range(2, 6):
        for word in product([None, *range(k)], repeat=k):
            for omitted in (1, 2):
                allowed = len(set(word)) == k and (
                    None not in word or all(x not in word for x in range(omitted))
                )
                if allowed and omitted == 2:
                    assert set(word) == set(range(k))
                count += 1
        # With just one omitted part, a filler can take that part's place.
        example = [None, *range(1, k)]
        assert len(set(example)) == k and 0 not in example
    return count


def padding():
    # Every subset of selected layers, for every placement of the source interval.
    count = 0
    for r in range(1, 8):
        base, capacity = 4, r + 10
        layers = range(base + r, base + capacity + 1)
        for d in range(1, r + 2):
            for selected in combinations(layers, d):
                for lo in range(r + 2 - d):
                    t = [a - base - (lo + i) for i, a in enumerate(selected)]
                    assert 0 <= min(t) and max(t) <= capacity
                    # One shared bank of thresholds supplies all nonconstant wires.
                    copies = [(lo + i, t[i] - t[i - 1]) for i in range(1, d)]
                    assert all(multiplicity >= 0 for _, multiplicity in copies)
                    if selected[-1] == selected[0] + d - 1:
                        assert not any(m for _, m in copies)
                    for i, a in enumerate(selected):
                        w = lo + i
                        assert base + w + t[0] + sum(m for j, m in copies if w >= j) == a
                        count += 1
    return count


if __name__ == "__main__":
    print("orders", capacities(), "label tests", labels(), "selected weights", padding())
