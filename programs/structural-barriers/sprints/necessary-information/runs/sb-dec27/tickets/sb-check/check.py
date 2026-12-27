"""Independent finite tests for the two deterministic statements. Standard Python only."""

from itertools import combinations, product
from math import isqrt


def union_test():
    """All nonempty residual families on four tiles, including the empty mask."""
    masks = range(16)
    down = [sum(1 << m for m in masks if m | u == u) for u in masks]
    # family is a bitset of masks. Generate possible unions by adding one draw.
    count = 0
    for family in range(1, 1 << 16):
        members = [m for m in masks if (family >> m) & 1]
        unions = {0}
        for k in (1, 2, 3):
            unions = {u | m for u in unions for m in members}
            best = max((family & down[u]).bit_count() for u in unions)
            assert 16 * best**k >= len(members) ** k
            count += 1
    return count


def groups(masks):
    """Greedy removal with two representatives. The list order is public."""
    remaining = set(masks)
    while remaining:
        def covered(pair):
            return {m for m in remaining if m <= pair[0] | pair[1]}

        pairs = product(sorted(remaining, key=sorted), repeat=2)
        pair = max(pairs, key=lambda t: len(covered(t)))
        group = covered(pair)
        assert len(group) ** 2 * 2**7 >= len(remaining) ** 2
        yield pair, group
        remaining -= group


def sparse():
    """Seven independent bits. Every nonempty mask also allows question zero."""
    tiles = range(1, 8)
    masks = [frozenset(s) for d in range(3) for s in combinations(tiles, d)]
    classes = list(groups(masks))
    index = {m: i for i, (_, group) in enumerate(classes) for m in group}
    assert len(index) == sum(len(g) for _, g in classes) == len(masks)
    ys = list(product(range(2), range(128)))

    def P(m, z):
        return z in m or (z == 0 and bool(m))

    def Q(y, z):
        gated, word = y
        return not gated or z == 0 or not (word >> (z % 7) & 1)

    def D1(c, y, z):
        return c ^ (y[1] >> (z - 1) & 1) if z else 0

    def D2(w, z):
        return (w & z).bit_count() % 2

    def beta(x, y):
        c, m = x
        return next(w for w in range(8)
                    if all(D2(w, z) == D1(c, y, z) for z in m if Q(y, z)))

    def A(x):
        return x[0], index[x[1]]

    def B(header, y):
        pair, _ = classes[header[1]]
        return header, tuple(beta((header[0], m), y) for m in pair)

    def D(report, z):
        header, entries = report
        pair, _ = classes[header[1]]
        return next((D2(w, z) for m, w in zip(pair, entries) if P(m, z)), 0)

    checked = 0
    for x, y in product(product(range(2), masks), ys):
        w, report = beta(x, y), B(A(x), y)
        for z in range(8):
            if P(x[1], z) and Q(y, z):
                assert D2(w, z) == D(report, z) == D1(x[0], y, z)
                checked += 1
    # The ungated inputs in the largest class contain a 16-clique.
    group = max((g for _, g in classes), key=lambda g: len(set().union(*g)))
    support = sorted(set().union(*group))
    patterns = {tuple(D1(0, (0, v), z) for z in support) for v in range(128)}
    assert len(patterns) == 16 > 2**3
    return len(classes), checked, len(patterns)


def rectangles(h, b):
    """Enumerate reader sides. The largest supplier side is the intersection."""
    t = b * h
    words = list(product(range(h), repeat=t))
    columns = [sum(1 << n for n, x in enumerate(words) if x[u] == i)
               for u, i, _ in product(range(t), range(h), range(b))]
    full = (1 << len(words)) - 1
    assert sum(c.bit_count() for c in columns) == t * b * len(words)
    largest = 0
    for size in range(1, len(columns) + 1):
        for side in combinations(columns, size):
            common = full
            for c in side:
                common &= c
            largest = max(largest, size * common.bit_count())
    assert largest * t * h == t * b * len(words)
    return (1 << len(columns)) - 1


def partitions(words):
    if not words:
        yield ()
        return
    x, *rest = words
    for parts in partitions(rest):
        yield ((x,),) + parts
        for i, cell in enumerate(parts):
            yield parts[:i] + ((x,) + cell,) + parts[i + 1:]


def table(easy):
    """h=t=2 and b=1. Enumerate full reader columns, shared across all headers."""
    words = list(product(range(2), repeat=2))
    choices = list(product(range(2), repeat=4))  # one answer for each (u,i)
    parts = list(partitions(words))
    assert len(parts) == 15

    def works(columns, cells):
        return all(any(all(d[2 * u + x[u]] == v[0 if easy else x[u]]
                           for x in cell) for d in columns)
                   for cell in cells for u in range(2) for v in words)

    # Four columns always suffice by copying the whole table. Test all
    # smaller bit budgets without using the projection inequality.
    whole = [v + v for v in words]
    assert works(whole, (tuple(words),))
    costs = [2, 2, 2]
    for cells in parts:
        for q in range(2):
            if any(works(cols, cells) for cols in combinations(choices, 2**q)):
                for p in range(3):
                    if len(cells) <= 2**p:
                        costs[p] = min(costs[p], q)
    assert costs == ([1, 1, 1] if easy else [2, 2, 1])
    return costs


def ledger():
    """Check the pinned worst-case path, including both sides of padding jumps."""
    def pad(n):
        return 4 ** (((n - 1).bit_length() + 1) // 2)

    values = sorted({4**i + j for i in range(21) for j in (-1, 0, 1)} - {0})
    for r, b in product(values, repeat=2):
        header, copies = r, 1
        if b < r:
            R, B0 = pad(r), pad(b)
            header = 0
            while R > 4 * B0:
                k = isqrt(R * B0)
                assert k * k == R * B0 and R % (4 * k) == 0
                header += 4 * k
                copies += R // k
                R //= 4
            header += R
        assert header**2 <= 48**2 * r * b
        assert (header + (copies - 1) * b) ** 2 <= 48**2 * r * b
    return len(values) ** 2


if __name__ == "__main__":
    print("mask families and list sizes:", union_test())
    print("sparse groups, legal triples, clique:", sparse())
    print("reader sides:", [rectangles(*s) for s in ((2, 1), (2, 2), (3, 1))])
    print("report bits for p=0,1,2 (hard, control):", table(False), table(True))
    print("padding pairs:", ledger())
