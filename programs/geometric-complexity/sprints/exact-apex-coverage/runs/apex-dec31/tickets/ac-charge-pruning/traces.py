"""Word projections and formal slots of one reconvergent fixture."""
from itertools import combinations, product
from math import comb


def projections():
    # All families in dimension four and each target size.
    bits = tuple(product((0, 1), repeat=4))
    masks = {}
    for n in range(1, 5):
        masks[n] = []
        for idx in combinations(range(4), n):
            fibers = {}
            for j, x in enumerate(bits):
                y = tuple(x[i] for i in idx)
                fibers[y] = fibers.get(y, 0) | 1 << j
            masks[n].append(tuple(fibers.values()))
    counts = [0] * 4
    extrema = [16] * 4
    for labels in range(1 << 16):
        bad = 16 - labels.bit_count()
        for n in masks:
            if any(all(labels & a for a in branch) for branch in masks[n]):
                counts[n-1] += 1
            else:
                extrema[n-1] = min(extrema[n-1], bad)
    assert extrema == [sum(comb(4, i) for i in range(5-n)) for n in masks]
    return counts, extrema


def rows():
    # Physical maximum choices at three shared tags and an addition.
    # Each expression carries only formal slopes, with no price evaluation.
    a, b, c = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    add = lambda x, y: tuple(u+v for u, v in zip(x, y, strict=True))
    table = {}
    for i, j, k in product((0, 1), repeat=3):
        u = (a, b)[i]
        v = (add(u, u), c)[j]
        z = (add(u, v), add(u, c))[k]
        table[i, j, k] = add(z, v), add(z, u)
    checks = 0
    for mask in range(1, 256):
        # Mark each whole trace conservatively, including unused choices.
        picked = [t for j, t in enumerate(table) if mask & (1 << j)]
        use = [{t[i] for t in picked} for i in range(3)]
        for t in picked:
            assert all(t[i] in use[i] for i in range(3))
        before = set(table.values())
        after = {table[t] for t in product(*use)}
        assert {table[t] for t in picked} <= after <= before
        checks += 1
    return checks


if __name__ == "__main__":
    print("full families and smallest deleted sets", projections())
    print("fixed slot masks", rows())
