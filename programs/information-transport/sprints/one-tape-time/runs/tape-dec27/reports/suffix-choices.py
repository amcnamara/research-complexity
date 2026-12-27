"""Finite tests of the list counting step in the first audit. No machine model."""

from itertools import product
from math import comb, prod


def budgets(length, cap):
    """All positive vectors of this length with total at most cap."""
    if length == 0:
        yield ()
    else:
        for first in range(1, cap - length + 2):
            for tail in budgets(length - 1, cap - first):
                yield (first,) + tail


def adaptive_test(d, k, menus, rate):
    # A list is a cyclic interval. Its location uses the past and the menu.
    # Size <= rate*t. Find the cheapest t *after* observing the current choice.
    success = set()
    for entry in range(menus):
        counts = {}
        for word in product(range(d), repeat=k):
            shift = entry
            costs = []
            for j in word:
                rank = (j - shift) % d
                costs.append(1 + rank // rate)
                shift = (3 * shift + j + 1) % d
            if sum(costs) <= 2 * k:
                success.add(word)
                key = tuple(costs)
                counts[key] = counts.get(key, 0) + 1
        for vector, count in counts.items():
            assert count <= prod(rate * t for t in vector)
    assert len(success) <= menus * rate**k * comb(3 * k, k)
    return len(success)


if __name__ == "__main__":
    for k in range(1, 11):
        vectors = list(budgets(k, 2 * k))
        assert len(vectors) == comb(2 * k, k)
        assert sum(map(prod, vectors)) == comb(3 * k, k) <= 8**k
    cases = [(9, 4, 2, 1), (13, 4, 3, 1), (19, 3, 2, 2)]
    for case in cases:
        print(case, adaptive_test(*case))
    # The same entry predicts only one index, then repeats that first index.
    # Sampling a single index repeatedly beats the independent-choice bound.
    d, k = 32, 4
    assert 1 / d > (8 / d)**k
    print("Weighted counts through k=10 and repeated-index control passed.")
