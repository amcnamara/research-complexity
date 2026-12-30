"""Check heights, cuts and the sparsity count on the prior explicit path layout."""
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
from random import Random
import sys

# Pinned in readout.md. No unpublished data or local board required.
BASE = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(BASE / "cancellation-boundary/runs/cancellation-boundary-dec29"
                       / "tickets/sparse-count"))
from mask import placements
from raw import order, length


def shifts(plan, loc):
    """Count horizontal steps by height without materializing prefix wires."""
    groups, links = plan
    n = len(groups)
    size = sum(map(len, groups))
    label = [i for i, g in enumerate(groups) for _ in g]
    events = Counter()
    cells = []
    paths = []

    def segment(row, p, q, owner):
        # In the old affine construction, canonical sites on this whole
        # row are constants or signed copies of the same group single.
        lo, hi = sorted((min(loc[row], loc[p]), min(loc[row], loc[q])))
        if lo < hi:
            events[lo] += 1
            events[hi] -= 1
            paths.append((lo, hi, owner))

    for b in range(size):
        ports = sorted(range(size + 3*b, size + 3*b + 3), key=loc.get)
        segment(b, ports[0], ports[-1], label[b])
    for u, v, edge in links:
        for i, j in [(u, v), (v, u)]:
            segment(size + i, i // 3, size + j, label[u // 3])
        if edge is not None:
            cells.append((min(loc[v // 3], loc[size + v]), edge))

    q = comb(n, 2)
    heights = Counter(h for h, _ in cells)
    assert sum(heights.values()) == q and max(heights.values()) <= 2
    assert sorted(e for _, e in cells) == list(combinations(range(n), 2))
    # Every crossed height is attained once on the corresponding monotone path.
    crossed = left = total = mass = 0
    for k in range(len(loc)):
        left += heights[k]
        crossed += events[k]
        assert min(left, q - left) <= (n - 1) * crossed
        mass += min(left, q - left)
        total += crossed
    assert left == q and crossed == 0
    assert total == sum(b - a for a, b, _ in paths) <= length(plan, loc)
    assert mass >= sum((q + 1 - 2*j) // 2 for j in range(1, q//2 + 1))

    # For every shift each unpinned label can meet only one block of
    # free readers in the exact construction. Pin the whole row owner
    # even when a crossing site would be constant.
    tests = 0
    for width in {1, max(1, n*n//256), n, n+1}:
        crossings = 0
        for offset in range(width):
            def slab(h):
                return (h + offset) // width

            pinned = set()
            for a, b, i in paths:
                jumps = slab(b) - slab(a)
                crossings += jumps
                if jumps:
                    pinned.add(i)
            incident = {}
            for h, (i, j) in cells:
                if i not in pinned and j not in pinned:
                    for g in (i, j):
                        assert incident.setdefault(g, slab(h)) == slab(h)
            if width <= n*n//256:
                assert 2*len(pinned) >= n
            tests += 1
        assert crossings == total
    return tests


def flip_test():
    # Units of one eighth, testing the opposite-splice inequalities.
    for e, single, c, u in product(range(5), range(-10, 19), (0, 8), range(-10, 11)):
        if -e <= u <= e and u+c <= single+e and 8-u-c <= 8-single+e:
            assert abs(single - c) <= 2*e
    # Sharpness for the two tests alone, not for an entire readout.
    for c, u in [(8, -2), (0, 2)]:
        assert -2 <= u <= 2 and u+c <= 4+2 and 8-u-c <= 4+2


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    flip_test()
    rng = Random(1819)
    count = total = 0
    for n in [*range(4, 13), 16, 23, 32, 48, 64]:
        plan = placements(n)
        for mode in ("long", "short", "shuffle"):
            total += shifts(plan, order(plan, mode, rng))
            count += 1
    print(count, "layouts,", total, "shifted partitions")
