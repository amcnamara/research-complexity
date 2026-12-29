"""Replay the overlap composition, including surplus ranks and padded flags."""

from fractions import Fraction
from itertools import product


def flags(starts, r):
    """Explicit selector. Pad with never-true split comparisons."""
    size = len(starts)
    h = (size - 1).bit_length()
    bits = [True]
    binary, unary = 0, 0
    for j in range(h):
        stride = 1 << (h - j - 1)
        mids = [(2 * p + 1) * stride for p in range(len(bits))]
        points = [a < size and r >= starts[a] for a in mids]
        terms = [u and v for u, v in zip(bits, points)]
        right = any(terms)
        binary += 4 * len(bits) - 1
        unary += 1
        bits = [u and v for u in bits for v in (not right, right)]
    assert binary + unary == 4 * ((1 << h) - 1) and unary == h
    assert sum(bits) == 1 and bits.index(True) == sum(x <= r for x in starts) - 1
    return bits[:size]


def partitions(d):
    """Enumerate every admissible choice of retained ends on the coarse grid."""
    m = (d + 2) // 8
    count = 2 * m + 1
    grid = [j * (d - 1) // count for j in range(count + 1)]
    for keep in product((False, True), repeat=count - 1):
        ends = [j for j, yes in enumerate(keep) if yes] + [count - 1]
        starts = [grid[j + 1] for j in [-1] + ends[:-1]]
        if any(grid[j + 1] - a > 8 for a, j in zip(starts, ends)):
            continue
        yield grid, starts, ends


def run():
    layouts = ranks = 0
    for d in range(6, 51, 2):
        overlaps = set()
        for grid, starts, ends in partitions(d):
            layouts += 1
            count = len(grid) - 1
            overlaps.add(count - len(ends))
            observed = []
            for r in range(d + 1):
                ranks += 1
                f = flags(starts, r)
                prefix = [any(f[:i + 1]) for i in range(len(f))]
                for i, a in enumerate(starts):
                    assert prefix[i] == (starts[f.index(True)] <= a)
                current = min(count - 1, sum(a <= r for a in grid) - 1)
                for live, target in [(0, 0), (1, 1), (1, int(r >= d - 1))]:
                    # Only the selected start contributes. For target 1
                    # allow only the forced pass. For 0 pass every free test.
                    z = r >= d - 1
                    start = starts[f.index(True)]
                    for i in range(8):
                        t = start + i
                        oracle = (t == r) if target else not (t <= r < t + 8)
                        z |= (t <= r) and oracle
                    release = [any(active and side != j % 2 and r >= grid[j]
                                   for active, j in zip(f, ends)) for side in (0, 1)]
                    out = [live and (z or permit) for permit in release]
                    assert all(out) == target
                    if not live:
                        assert not any(out)
                    elif not target:
                        assert not out[current % 2]
                        assert (not any(out)) == (current not in ends)
                        if r == grid[current]:
                            observed.append(out)
            assert len(observed) == count
            assert sum(not any(o) for o in observed[:-1]) == count - len(ends)
            drops = sum(any(x > y for x, y in zip(left, right))
                        for left, right in zip(observed, observed[1:]))
            assert drops == len(ends) - 1
        assert set(range((d + 2) // 8 + 1)) <= overlaps
    print("cover layouts", layouts, "rank cases", ranks)


def prices():
    f = Fraction
    common = f(1, 40 * 1024**2) + f(256 * 1001, 120 * 1024**3) + f(47, 10**7)
    bound = lambda ratio: common + f(4, 5000) * (ratio + f(6, 64 * 3))
    assert bound(1) < f(1, 1200)
    assert bound(f(7, 10)) == f(4653417629, 7864320000000) < f(5, 8192)
    for width, saving in ((4, 16), (5, 16), (7, 17), (8, 17), (14, 18)):
        assert (19200 * width).bit_length() - 1 == saving
    for width, saving, factor in ((5, 17, f(6000, 8192)), (8, 18, f(75, 128))):
        assert f(1, 2) < factor == f(19200 * width, 1 << saving) < 1
    print("mean degree control", bound(f(7, 10)))


if __name__ == "__main__":
    prices()
    run()
