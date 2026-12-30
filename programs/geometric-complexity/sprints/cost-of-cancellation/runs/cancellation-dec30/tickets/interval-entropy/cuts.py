"""Replay the two elimination orders on the explicit binary controls."""
from collections import Counter
from itertools import product
from math import gcd
from values import footprint


def rank(rows):
    pivots = {}
    for a in rows:
        for i in range(len(a)):
            if a[i] == 0:
                continue
            if i not in pivots:
                pivots[i] = a
                break
            b = pivots[i]
            a = [b[i]*x - a[i]*y for x, y in zip(a, b, strict=True)]
            d = gcd(*a)
            if d:
                a = [x//d for x in a]
    return len(pivots)


def test(p, q, compressed):
    t = p
    options = list(product((1, -1), range(t), range(q)))
    all_rows = (1 << len(options)) - 1
    live = all_rows
    # A past nonoption hinge subtracts its value from the option
    # footprint. A merged option adds its hinge to a single price.
    # Column signs do not change rank. Equal columns can be merged.
    columns = set()
    pieces = {}
    remaining = Counter()
    for side, i, j in options:
        masks = []
        for b in range(2):
            data = 0
            comp = 0
            for idx, (bank, u, v) in enumerate(options):
                if side == bank:
                    if footprint((i, j), b, (u, v), q):
                        data |= (1 << idx)
                    else:
                        comp |= (1 << idx)
            masks.append((data, comp))
        path = []
        comp = []
        for b in range(2):
            for l in range(p):
                path.extend([masks[b][0]] * 2)
                comp.append(masks[b][1])
        path.pop()
        assert len(path) == 4*p-1
        pieces[side, i, j] = (path, comp)
        for _ in range(2):
            remaining.update(path)
            remaining.update(comp)

    records = []
    seen = {}

    def cut(with_edge=False):
        # Only the next path vertex can carry a further coefficient.
        # Its column may also hit options, so include it separately.
        key = (frozenset(columns), live, with_edge)
        if key not in seen:
            inds = [i for i in range(len(options)) if (live >> i) & 1]
            rows = [[(col >> i) & 1 for i in inds] for col in columns]
            seen[key] = rank(rows) + with_edge
        records.append(seen[key])

    def remove(mask, more):
        remaining[mask] -= 1
        if not remaining[mask]:
            del remaining[mask]
        if more:
            cut(True)
            columns.add(mask & live)
        else:
            columns.add(mask & live)
            cut()

    def merge(i, j):
        nonlocal live, columns
        if i is None:
            return j
        assert i != j and (live >> i) & (live >> j) & 1
        assert all(((mask >> i) ^ (mask >> j)) & 1 == 0 for mask in remaining)
        live ^= 1 << j
        columns = {col & live for col in columns} | {1 << i}
        cut()
        return i

    for side in (1, -1):
        previous = None
        for shift in range(q):
            current = None
            for i in range(p):
                s = (side, i, (i + shift) % q)
                path, comp = pieces[s]
                for _ in range(2):
                    for j, mask in enumerate(path):
                        if j + 1 < len(path):
                            assert mask & ~path[j+1] == 0
                        remove(mask, j+1 < len(path))
                    for mask in comp:
                        remove(mask, False)
                if compressed:
                    current = merge(current, options.index(s))
            if compressed:
                previous = merge(previous, current)
    assert not remaining
    if compressed:
        assert live.bit_count() == 2
        i, j = [i for i in range(len(options)) if (live >> i) & 1]
        merge(i, j)
    else:
        assert records[-1] == 2*t*q
        for j in range(1, len(options)):
            merge(0, j)
    assert live.bit_count() == 1
    records.append(0)  # final positive part
    assert len(records) == 2*t*q*(12*p-1)
    if compressed:
        assert max(records) <= 7
    return len(records), max(records)


if __name__ == "__main__":
    for p, q in ((3, 3), (4, 4), (6, 3)):
        regular = test(p, q, False)
        compressed = test(p, q, True)
        assert regular[0] == compressed[0]
        print("p q / gates / maximum cut ranks", p, q, regular[0], regular[1], compressed[1])
