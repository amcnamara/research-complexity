"""Check the projection, cover and batching rules for the full-seed scale."""
from itertools import product

from replay import gf4


def projection():
    # Two-level GF(16) and GF(4). A fixed aligned block visits each
    # coordinate (x,y,label) exactly once. Chunk order matters.
    def coordinate(u, x, y):
        value = u % 16
        for bit in range(4):
            if u >> (4 + bit) & 1:
                value ^= x
            x = (x << 1) ^ (19 if x >= 8 else 0)
        return 4 * (4 * x + y) + ((value % 4) ^ gf4(value // 4, y))

    rows = [tuple(coordinate(u, x, y) for x in range(16) for y in range(4))
            for u in range(256)]
    for start in range(0, len(rows), 4):
        assert sorted(sum(rows[start:start + 4], ())) == list(range(256))
    unaligned = [len(set(sum(rows[s:s + 4], ()))) for s in range(len(rows) - 3)
                 if s % 4]
    assert min(unaligned) < 256
    print("Aligned permutations, deficient unaligned windows, minimal coverage:",
          64, sum(count < 256 for count in unaligned), min(unaligned))


def batch_test():
    # Full physical tiles. (a,b) represents a contiguous window footprint
    # from tile a to tile b inclusive. Include gaps, nesting and ties.
    n = 5
    ranges = [(a, b) for a in range(n) for b in range(a, n)]
    tried = tight = skipped = 0
    for windows in product(ranges, repeat=4):
        active = [{j for j, (a, b) in enumerate(windows) if a <= i <= b}
                  for i in range(n)]
        starts = [sum(a <= i for a, _ in windows) for i in range(n)]
        for d in range(1, len(windows) + 1):
            tried += 1
            buckets = {}
            for i in range(n):
                if len(active[i]) <= d:
                    buckets.setdefault(starts[i] // d, set()).update(active[i])
            assert len(buckets) <= len(windows) // d + 1
            if buckets:
                skipped += max(buckets) - min(buckets) + 1 > len(buckets)
            for touched in buckets.values():
                assert len(touched) < 2 * d
                tight += len(touched) == 2 * d - 1 and d > 1
    assert tight and skipped
    print("Footprint cases, tight batches with D > 1, skipped ranks:", tried, tight, skipped)


def cover_test():
    # Arbitrary intervals of scanned sites, including a single site. Charge
    # both overhangs. Later enlarge a union of bad tiles with a finer grid.
    span = 9
    ranges = [(a, b) for a in range(span) for b in range(a, span)]
    tried = clipped = 0
    for left, right in product(ranges, repeat=2):
        for w in range(2, 6):
            for shift in range(w):
                def tile(x):
                    return (x + shift) // w

                visits = [set(range(tile(a), tile(b) + 1)) for a, b in (left, right)]
                bad = visits[0] & visits[1]
                length = w * len(bad)
                bound = sum(b - a + 1 + 2 * w for a, b in (left, right))
                assert 2 * length <= bound
                if not bad:
                    continue
                a, b = min(bad) * w - shift, (max(bad) + 1) * w - shift
                clipped += a < 0 or b > span
                assert length == b - a
                for fine in range(1, w):
                    for delta in range(fine):
                        lo = (a + delta) // fine
                        hi = (b - 1 + delta) // fine
                        assert (hi - lo + 1) * fine <= length + 2 * fine
                        tried += 1
    assert clipped
    print("Fine covers and overhanging coarse unions:", tried, clipped)


if __name__ == "__main__":
    projection()
    batch_test()
    cover_test()
