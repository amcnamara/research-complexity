"""Small irregular windows. Compare greedy choices to an independent exhaustive maximum."""

from itertools import combinations, product
from bisect import bisect_left


def packings(windows):
    for size in reversed(range(len(windows)+1)):
        for items in combinations(windows, size):
            if all(b < c or d < a for (a, b), (c, d) in combinations(items, 2)):
                return size
    raise AssertionError


def greedy(windows, initial=None):
    order = sorted(windows, key=lambda w: (w[1], sum(w)))
    result = []
    last = initial
    for left, right in order:
        if last is None or left > last:
            result.append((left, right))
            last = right
    return result


def grid(k, windows):
    low, high = 2**k, 2**(k+1)
    hit = greedy(windows)
    anchors = [min(high, max(low, y)) for _, y in hit]
    assert all(any(l <= a <= r for a in anchors) for l, r in windows)
    cells = {low, high, *anchors}
    for a, j, sign in product(anchors, range(k+1), (-1, 1)):
        x = a + sign*2**j
        if low <= x <= high:
            cells.add(x)
    assert len(hit) <= len(cells) <= 2 + (2*k+3)*len(hit)
    ordered = sorted(cells)
    for left, right in windows:
        n = (left+right)//2
        i = bisect_left(ordered, n)
        if ordered[i] != n:
            assert left <= ordered[i-1] < n < ordered[i] <= right
            for t in range(ordered[i-1]+1, ordered[i]+1):
                assert left <= t <= right
    return hit, anchors


def exhaustive():
    cases = 0
    one_sided = 0
    for k, options in [(1, range(7)), (2, range(6)), (3, (0, 1, 5))]:
        low, high = 2**k, 2**(k+1)
        for radii in product(options, repeat=high-low+1):
            windows = [(n-r, n+r) for n, r in enumerate(radii, low)]
            hit, anchors = grid(k, windows)
            assert len(hit) == packings(windows)
            bare = sorted({low, high, *anchors})
            for n, r in enumerate(radii, low):
                i = bisect_left(bare, n)
                if bare[i] != n and max(n-bare[i-1]-1, bare[i]-n) > r:
                    one_sided += 1
                    break
            cases += 1
    assert one_sided
    print("irregular blocks, failures without extra points", cases, one_sided)


def separated():
    tests = 0
    for radii in product(range(3), repeat=9):
        windows = [(n-r, n+r) for n, r in enumerate(radii, 1)]
        intervals = greedy(windows, initial=0)
        for n in range(len(intervals)//2):
            left, right = intervals[2*n]
            ft = intervals[2*n-1][1] if n else 0
            ft_next = intervals[2*n+1][1]
            assert ft < left <= right < ft_next
            tests += 1
    print("strictly separated numerical cuts", tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    exhaustive()
    separated()
