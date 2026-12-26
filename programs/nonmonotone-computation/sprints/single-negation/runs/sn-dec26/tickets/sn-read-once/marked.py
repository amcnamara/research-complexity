"""Control on the main-tag slice of the marked exterior, with no probe tags."""
from itertools import product


def trial(k):
    width = 2*k
    full = (1 << width) - 1
    choices = [s for s in range(1 << width) if s.bit_count() == k]
    # Upward closure of all accepted pairs of exact sets.
    good = bytearray(1 << (2*width))
    for x, y in product(choices, repeat=2):
        if x != y and (x | y) & 1:
            good[x | y << width] = 1
    for j in range(2*width):
        bit = 1 << j
        for i in range(len(good)):
            if i & bit:
                good[i] |= good[i ^ bit]
    count = passing = low_misses = extra = 0
    for x, y in product(range(1 << width), repeat=2):
        m = min(x.bit_count(), y.bit_count()) >= k
        g = ((x & y).bit_count() >= k or
             min((x & ~1).bit_count(), (y & ~1).bit_count()) >= k)
        repair = ((x & 1 and x.bit_count() > k) or (y & 1 and y.bit_count() > k))
        disabled = bool(m and g and repair)
        low, high = m and g and disabled, m
        answer = low if g else high
        direct = bool(m and (x | y) & 1 and (x | y).bit_count() >= k+1)
        assert direct == answer == good[x | y << width]
        if x in choices and y in choices:
            assert not low and high
            if x == y:
                assert not answer and (x | y << width).bit_count() + 3 == 2*k+3
            elif (x | y) & 1:
                assert answer
        passing += answer
        low_misses += answer and not low
        extra += high and not answer
        count += 1
    assert count == (full + 1)**2
    print("k", k, "main words", count, "passing", passing,
          "low misses", low_misses, "high errors", extra)


def price():
    # One distinct test can spoil several edges if it uses two ports at
    # one vertex. Price its exact effect on the complete four-vertex graph.
    ports = []
    for i in range(4):
        neighbors = [v for v in range(4) if v != i]
        for bits in range(8):
            ports.append({tuple(sorted((i, v))): bits >> j & 1
                          for j, v in enumerate(neighbors)})
    counts = [0] * 4
    for i, p in enumerate(ports):
        for q in ports[:i]:
            affected = [e for e in p.keys() & q.keys() if p[e] != q[e]]
            counts[len(affected)] += 1
    assert counts == [192, 240, 48, 16]
    print("K4 pairs by number of affected edges", counts)


if __name__ == "__main__":
    for size in (2, 3, 4):
        trial(size)
    price()
