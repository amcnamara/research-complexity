"""Finite checks for the hour-seven padding argument. Run with python3 -B."""
from itertools import combinations
from math import comb


def check_extremes():
    for v in range(128, 100_001):
        q = comb(v, 2)
        threshold = (v + 1) // 2
        core = v // 64
        joined = threshold - core
        spare = v - core - threshold
        assert 3 * comb(threshold + core, 2) < q
        assert 3 * (comb(joined, 2) + spare * joined) > 2 * q
    return 100_001 - 128


def check_routes():
    profiles = paths = 0
    # Abstract edge slots. All possible offsets step by one before filling.
    for j in range(1, 5):
        for width in range(1, 6):
            steps = j * width
            for weights in combinations(range(11, 23), steps):
                profiles += 1
                for base in range(0, 12):
                    add = [w - base - z for z, w in enumerate(weights)]
                    assert min(add) >= 0 and max(add) <= 22
                    assert all(x <= y for x, y in zip(add, add[1:]))
                    for i in range(j):
                        for offset in range(j * (width - 1) + 1):
                            z = offset + i
                            assert base + z + add[z] == weights[z]
                            if i + 1 < j:
                                assert add[z + 1] >= add[z]
                            paths += 1
    return profiles, paths


if __name__ == "__main__":
    print(check_extremes(), *check_routes())
