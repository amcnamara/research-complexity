"""Exact finite checks for the layer profile. Only integer interval arithmetic."""

from itertools import product


def check(profile, h, d):
    # Negative entries are unpromised. Zeroes may carry an adjacent band index.
    z = [w for w, value in enumerate(profile) if value >= 0]
    by_windows = [0] * d
    for left in range(1 - h, len(profile)):
        inside = [w for w in z if left <= w < left + h]
        for k in range(h):
            if k + d <= len(inside):
                for i in range(d):
                    by_windows[i] += profile[inside[k + i]]
    by_spans = [
        sum(profile[z[k + i]] * max(0, h - z[k + d - 1] + z[k])
            for k in range(len(z) - d + 1))
        for i in range(d)
    ]
    assert by_spans == by_windows
    for cap in (1, 2, 4):
        clipped = sum(min(profile[w], cap) for w in z)
        assert min(by_windows) >= h * clipped - (d - 1) * (len(profile) - 1 + h) * cap
    return min(by_windows), max(by_windows)


def replay():
    tests = unequal = 0
    for profile in product((-1, 0, 1, 4), repeat=7):
        for h in (2, 4, 7):
            previous = h * sum(max(0, x) for x in profile)
            for d in range(1, h + 1):
                low, high = check(profile, h, d)
                assert low <= previous
                if d == 1:
                    assert low == high == previous
                previous = low
                tests += 1
                unequal += low != high
    # Same positive mass. Isolation loses it, neutral neighbours can restore it.
    assert check((4, -1, -1, 4, -1, -1, 4), 3, 2) == (0, 0)
    assert check((4, 0, -1, 4, 0, -1, 4), 3, 2) == (8, 16)
    assert check((4, 4, 4, -1, -1, -1, -1), 3, 2) == (16, 16)
    print("profiles, span comparisons, unequal index totals", 4**7, tests, unequal)


if __name__ == "__main__":
    replay()
