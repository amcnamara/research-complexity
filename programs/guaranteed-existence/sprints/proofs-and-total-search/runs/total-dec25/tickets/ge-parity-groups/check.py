"""Exact controls for endpoint grouping and individual completion counts."""

from collections import Counter
from itertools import product
from math import factorial, prod


def direct_weight(rows):
    # Expand over partial injections into the four surviving tags.
    total = 0
    for names in product([None, 0, 1, 2, 3], repeat=len(rows)):
        used = [v for v in names if v is not None]
        if len(used) != len(set(used)):
            continue
        holes = len(rows) - len(used)
        total += ((-1)**holes * factorial(holes)
                  * prod(row[u] for row, u in zip(rows, names) if u is not None))
    return total


def sign_classes(n):
    # Contrast for a nonzero word has values (1,-1,0,0).
    counts = Counter({(1, True): 1})
    for _ in range(n):
        new = Counter()
        for (a, zero), multiplicity in counts.items():
            for pair, b in enumerate((1, -1, 0, 0)):
                new[a*b, zero and pair == 0] += multiplicity
        counts = new
    assert sum(counts.values()) == 4**n
    return counts


def joint_control():
    # The parent component on 16 sites. Conditional on the retained edge,
    # the third residual is uniform and the fourth equals the third.
    for groups in (2, 4):
        classes = sign_classes(16 // groups)
        a_slice = w_slice = sink = mass = 0
        for state in product(classes, repeat=groups):
            count = prod(classes[key] for key in state)
            value = direct_weight([(1, 1, a, a) for a, _ in state])
            if all(zero for _, zero in state):
                a_slice -= count * value
            else:
                w_slice -= count * value
            sink += count * value
            mass += count
        assert mass == 4**16 and a_slice + w_slice == sink == 0
        assert a_slice == (-6 if groups == 2 else 0)
        print("groups, two source answer totals, sink total",
              groups, a_slice, w_slice, sink)


def row_table(site):
    # Old tags e0,e1,e2 use just one bit at the indicated site.
    # Enumerate the target and every relevant off-diagonal coefficient.
    slots = [j for j in range(3) if site != j]
    entries = Counter()
    for target in range(4):
        for values in product(range(4), repeat=len(slots)):
            cols = dict(zip(slots, values))
            if all(target ^ cols.get(j, 0) == 1 for j in range(3)):
                entries[target] += 1
    return entries


def tight_count():
    t = 8
    tables = [row_table(i) for i in range(t)]
    assert tables[:3] == [{1: 1}]*3
    assert tables[3:] == [{0: 1, 1: 1, 2: 1, 3: 1}]*(t-3)
    total = hits = 0
    for reply in product(*tables):
        # Every old residual is 01 throughout. Their odd sums are fixed
        # and invalid. Even sums have the new, zero-tag residual.
        for mask in range(8):
            old = mask.bit_count() % 2
            residual = (1,)*t if old else reply
            valid = all(bool(mask & (1 << i)) == (residual[i] == 0) for i in range(t))
            if mask:
                assert not valid
            else:
                hits += valid
        total += 1
    assert (hits, total) == (3**(t-3), 4**(t-3))
    print("valid zero-tag replies and all replies", hits, total)


def thresholds():
    # Only integer lower-bound comparisons, with no logarithmic rounding.
    for t in (16, 32, 64, 128, 256, 1024):
        old = next(depth for depth in range(t-1) if t < 2**(depth+1) * (depth+3))
        new = next(depth for depth in range(t-1) if 4**(t-depth-2) <= 2**(depth+1) * 3**(t-depth-2))
        assert 2*t <= 7*new + 8 and new > old
        print("sites, old bound, new bound", t, old, new)


if __name__ == "__main__":
    joint_control()
    tight_count()
    thresholds()
