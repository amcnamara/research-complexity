"""Replay DECIDE's endpoint and interior counts for the 4K census bands."""
from bisect import bisect_left
from itertools import combinations_with_replacement
from math import comb


def count_profiles(k):
    # In units of 1/(24k) above 1/3, endpoints are even and midpoints odd.
    # Each open interior is represented by its midpoint. Repeat values freely.
    profiles = clean = empty = differing = 0
    for labels in combinations_with_replacement(range(8 * k + 1), k):
        profiles += 1
        first_indices = []
        for cut in range(1, 8 * k, 2):
            first = bisect_left(labels, cut)
            if first < k and labels[first] == cut:
                continue
            # All labels in the suffix pass the midpoint with strict error < 1.
            assert first == 0 or labels[first - 1] <= cut - 1
            assert first == k or labels[first] >= cut + 1
            first_indices.append(first)
            empty += first == k
        assert len(first_indices) >= 3 * k
        clean += len(first_indices)
        differing += first_indices[0] != first_indices[-1]
    assert profiles == comb(9 * k, k)
    assert clean == 4 * k * comb(9 * k - 1, k)
    assert empty == sum(comb(2 * j + k, k) for j in range(4 * k))
    return profiles, clean, empty, differing


if __name__ == "__main__":
    rows = [count_profiles(k) for k in range(1, 5)]
    for k, row in enumerate(rows, 1):
        print(k, row)
    totals = tuple(map(sum, zip(*rows)))
    print("profiles, clean bands, empty lists, profiles with differing lists", totals)
    assert totals == (61992, 870080, 183098, 61783)
