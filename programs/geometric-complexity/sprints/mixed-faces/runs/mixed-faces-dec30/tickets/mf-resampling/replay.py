"""Exact finite checks of (13), pair availability, and the two rank orders."""
from itertools import product
from fractions import Fraction


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i in range(len(v)):
            a = v[i]
            if not a:
                continue
            if i not in pivots:
                pivots[i] = [x / a for x in v]
                break
            v = [x - a * b for x, b in zip(v, pivots[i])]
    return len(pivots)


def tags(u):
    e = [tuple(int(i == j) for i in range(u)) for j in range(u)]
    pairs = [(a + b, b + a) for a, b in product(e, repeat=2)]
    count = 0
    for z in product(range(2), repeat=2 * u):
        for left in [True, False]:
            cols = []
            for x, y in pairs:
                if (x if left else y) != z:
                    cols.append([(a - s) * (b - t)
                                 for a, s in zip(x, z if left else [0]*len(x))
                                 for b, t in zip(y, [0]*len(y) if left else z)])
            assert len(cols) >= u*u - 1 and rank(cols) == len(cols)
            count += 1
    return count


def patterns(h):
    masks = [[((i & a).bit_count() + c) % 2 for i in range(h)]
             for a, c in product(range(h), range(2))]
    for i in range(h):
        assert sum(row[i] for row in masks) == h
        for j in range(h):
            if i != j:
                assert sum(row[i] * (1-row[j]) for row in masks) == h//2
    return len(masks)


def orders():
    # Three readings of the same two inputs, private positions per member.
    # Vertically the two inputs still cost two dimensions.
    maps = [[[int(i == 2*t + j) for j in range(2)] for i in range(6)]
            for t in range(3)]
    horizontal = [sum((a[i] for a in maps), []) for i in range(6)]
    vertical = sum(maps, [])
    assert rank(horizontal) == 6 and rank(vertical) == 2
    # Stack changes from three batches. Later maps vanish on earlier positions.
    for bits in product([0, 1], repeat=3):
        a, b, c = bits
        rows = [[1, a, b], [0, 1, c], [0, 0, 1], [0, 0, 0]]
        changes = [[x-y for x, y in zip(s, t)] for s, t in zip(rows, rows[1:])]
        assert rank(changes) == 3
        for mask in product([0, 1], repeat=3):
            assert rank([[x*y for x, y in zip(v, mask)] for v in changes]) == sum(mask)


if __name__ == "__main__":
    print("All tag tests, both banks:", [tags(u) for u in (2, 3, 4)])
    print("Affine support patterns checked:", [patterns(h) for h in (4, 16, 64)])
    orders()
    print("Horizontal 6, vertical 2, all 64 triangular cut checks passed")
