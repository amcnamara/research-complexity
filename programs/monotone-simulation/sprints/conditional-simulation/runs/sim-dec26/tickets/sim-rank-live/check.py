"""Finite controls for the live comparison. Run with Python 3.10+ at repo root."""

from itertools import combinations, permutations
from math import comb, isqrt


def block(m):
    """Test every deletion in a small missing graph by independent sets."""
    t = m + 1
    left, right = range(t), range(t, 2 * t)
    free = [(a, b) for a in range(m) for b in range(t, t + m)]
    pins = list(combinations(left, 2)) + [(a, 2 * t - 1) for a in left]
    edges = free + pins
    # A deletion is admissible iff every (t+1)-subset contains an edge.
    trials = [sum(1 << i for i, (a, b) in enumerate(edges) if a in z and b in z)
              for z in map(set, combinations(range(2 * t), t + 1))]
    assert not any(a in right and b in right for a, b in edges)
    matrix_count = 1 << len(free)
    outcomes = [set() for _ in range(matrix_count)]
    for mask in range(1 << len(edges)):
        if all(mask & trial for trial in trials):
            outcomes[mask % matrix_count].add(mask.bit_count())
    # Union over submasks of the freely available missing edges.
    for bit in range(len(free)):
        for g in range(matrix_count):
            if g & (1 << bit):
                outcomes[g].update(outcomes[g ^ (1 << bit)])
    top = len(pins)
    for g, sizes in enumerate(outcomes):
        pm = any(all(g & (1 << (i * m + j)) for i, j in enumerate(perm))
                 for perm in permutations(range(m)))
        original = top + g.bit_count()
        assert sizes and sizes == set(range(min(sizes), original + 1))
        assert min(sizes) >= t and (t in sizes) == pm
        assert top in sizes  # the free common name is always legal
        # Even the rightmost allowed start of the preceding depth misses.
        length = comb(t, 2) + m * m + 1
        assert original - t < length
    return 1 << len(edges), matrix_count


def counts(v, deficit, t):
    h = (v + 1) // 2 - 1
    c = v - h
    s = (1 + isqrt(1 + 8 * (deficit - c))) // 2
    r = deficit - c - comb(s, 2)
    assert 3 <= s and 8 * s <= v and 0 <= r < s
    parts = [(s + 1, 1), (3, r), (2, c - t - s - 2 * r), (1, h - c + s + r - 1)]
    assert all(number >= 0 for _, number in parts)
    assert sum(number for _, number in parts) == h - t
    assert sum(size * number for size, number in parts) == v - 2 * t
    assert sum(comb(size, 2) * number for size, number in parts) == deficit - t


def windows():
    """All deficits at selected lengths, plus rightmost pivots at many lengths."""
    setups = pivots = 0
    for v in (512, 513, 767, 768, 1023, 1024, 1025, 1536, 2047, 2048, 4096):
        lo, hi = v * v // 512, v * v // 256
        for j in range(lo, hi + 1):
            for shift in (0, 1, v // 4):
                for t in (1, 4, v // 16):
                    counts(v, j - shift, t)
                    setups += 1
    for v in range(512, 8193):
        lo, hi = v * v // 512, v * v // 256
        for n in (comb(v, 2), 8 * v * v, 8 * (v + 1) ** 2 - 1):
            start = depth = 0
            while True:
                pivot = (start + n) // 2
                assert n - pivot == (n + 1) >> (depth + 1)
                if n - pivot <= hi:
                    break
                start = pivot + 1
                depth += 1
            assert 1 <= depth <= 11 and lo <= n - pivot <= hi
            assert pivot - start + 1 >= lo
            for length in (lo, hi - lo + 1):
                m = isqrt(length) // 4
                assert 16 * (m + 1) <= v and comb(m + 1, 2) + m * m < length
            pivots += 1
    return setups, pivots


def rankings():
    """All priority permutations and their induced binary tree depths."""
    total = 0
    for w in range(1, 9):
        for priority in permutations(range(w)):
            depth = [0] * w

            def visit(lo, hi, level):
                if lo == hi:
                    return
                pivot = min(range(lo, hi), key=priority.__getitem__)
                depth[pivot] = level
                visit(lo, pivot, level + 1)
                visit(pivot + 1, hi, level + 1)

            visit(0, w, 0)
            for labels in (priority, depth):
                prev, width, start = -1, 0, 0
                while start < w:
                    j = min(range(start, w), key=labels.__getitem__)
                    assert prev < labels[j]
                    assert all(i > labels[j] for i in labels[start:j])
                    width = max(width, j + 1 - start)
                    start, prev = j + 1, labels[j]
                assert width * len(set(labels)) >= w
                total += 1
    return total


if __name__ == "__main__":
    checks = [block(m) for m in range(4)]
    print("deletions, matrices:", tuple(map(sum, zip(*checks))))
    print("filler counts, rightmost pivots:", windows())
    print("priority orders including induced depths:", rankings())
