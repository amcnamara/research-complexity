"""Finite controls for the labelled-probe argument. Uses no clique subroutine."""
from itertools import combinations, combinations_with_replacement
from math import comb


def bounds(v):
    n = comb(v, 2)
    k, w, h, b = (v + 1) // 2, v // 2, v // 32, n // 64
    a = k - h - 2
    base = comb(k, 2) - 1 + h * (w - h) + a
    free = a * (w - h - 1)
    assert h <= a - 2 and 2 * h < w
    assert base + h * h + 1 + b <= (n + 2) // 3
    assert 2 * n // 3 + b <= base + free
    if v >= 1024:
        assert 300 * 4 * h**2 >= (v - 2) * (v - 3)
    return n, k, w, h, b, a, base, free


def check_rows():
    count = 0
    for h in range(1, 8):
        for l in combinations_with_replacement(range(h + 1), 2 * h):
            rows = l[::-1]
            x, y = sum(rows[::2]), sum(rows[1::2])
            assert 0 <= x - y <= h
            d = (x + y - h - 1) // 2
            if d >= 0:
                assert x >= d and y >= d + 1
            count += 1
    return count


def witness(v):
    n, k, w, h, b, a, base, free = bounds(v)
    core, outside = range(k), list(range(k, v))
    special, ordinary = range(h), range(h, h + a)
    common, pool = outside[:h], outside[:w - h]
    switch = (h, h + 1)
    fixed = set(combinations(core, 2)) - {switch}
    fixed.update((i, z) for i in special for z in outside[h:])
    fixed.update((i, pool[-1]) for i in ordinary)
    available = {(i, z) for i in ordinary for z in pool[:-1]}
    assert len(fixed) == base and len(available) == free
    # A complete free rectangle. Use the largest guaranteed number of drops.
    d = (2 * h * h - 1 - h) // 2
    inc = [(i, z) for i in special for z in common][:d]
    dec = [(i, z) for i in ordinary[2:2 + h] for z in common][:d + 1]
    assert set(dec) <= available
    slots = sorted(available - set(dec))
    hidden = set(inc + dec + [switch])
    assert len(hidden) == 2 * d + 2
    count = 0
    for t in [(n + 2) // 3, n // 2, 2 * n // 3]:
        extra = t - (base + d + 1 + b)
        assert 0 <= extra <= len(slots) - 2 * b
        for side in (0, 1):
            frozen = fixed | set(slots[side:2 * b:2]) | set(slots[2 * b:2 * b + extra])
            for score in range(2 * d + 2):
                j, f = divmod(score, 2)
                g = frozen | set(inc[:j]) | set(dec[:d + 1 - j - f])
                if f:
                    g.add(switch)
                assert len(g) == t and g - hidden == frozen
                deg = [0] * v
                for i, z in g:
                    deg[i] += 1
                    deg[z] += 1
                assert min(deg[:k]) >= k - 1 > max(deg[k:])
                assert sum(z < k for i, z in g) == comb(k, 2) - 1 + f
                assert sum(max(0, x - (v - 1 - h)) for x in deg) == j
                count += 1
    return count


if __name__ == "__main__":
    for v in range(128, 100001):
        bounds(v)
    print("orders", 100001 - 128)
    print("row profiles", check_rows())
    print("graphs", sum(witness(v) for v in (128, 129, 192, 193, 256, 257)))
