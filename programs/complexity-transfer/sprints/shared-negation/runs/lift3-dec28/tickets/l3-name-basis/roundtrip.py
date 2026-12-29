"""One leaf, two shears, exact labels, and one arbitrarily wrong map.
Rows are represented by the high flags of their finite assignment tables.
No decoder for the relay or sampling of the large instance is used.
"""
from collections import Counter
from itertools import product

N = 4
units = (1, 2, 4, 8)
names = (0,) + units
space = (0, 3, 4, 7)
count = Counter()


def low(x):
    return x ^ ((x & 1) << 1)


def high(x):
    return x ^ ((x & 2) << 1)


def change(x):
    return low(high(x))


def back(x):
    return high(low(x))


def identity(x):
    return x


def label(i, v):
    # v has low four bits Y and fifth bit auxiliary.
    raw = (v & 1) | ((v & 4) >> 1) | ((v & 16) >> 2)
    return raw if i == 0 else (raw >> 1) | ((raw & 1) << 2)


def table(i, data):
    return {(label(i, v), v) for v in data}


def column(f, rank):
    return (3, 7, 13, 11)[rank] if f == 13 else f


def source(rank, basis, lists, translate=True):
    # Source columns are written in the native basis of this bank.
    def rhs(a, e, z):
        correction = z*column(e, rank)
        return basis(a) ^ (basis(correction) if translate else correction)

    return {(e, i, a): table(i, (y | (z << N) for y in space for z in range(2)
                                  if (y ^ rhs(a, e, z)) & ((1 << rank)-1) == 0))
            for e, i, a in product(lists, range(2), names)}


def add(left, right):
    count["additions"] += 1
    out = {(a ^ b, x ^ y) for a, x in left for b, y in right}
    assert len(out) == len({a for a, _ in out})
    return out


def convert(bank, old, new, coord, rank_flags, active):
    # All table sums materialize before routing. The old representation
    # of every requested name and auxiliary string is given by coord.
    out = {(f, j, a): set() for f, j, a in product(new, range(2), names)}
    for e in old:
        incoming = []
        for i in range(2):
            dest = {index: set() for index in out}

            def prepare(x):
                val = bank[e, i, 0]
                for bit in units:
                    if x & bit:  # predetermined support
                        val = add(val, bank[e, i, bit])
                return val

            u = {a: prepare(coord(a)) for a in names}
            for f, c in product(new, (0, 1)):
                dense = bank[e, i, 0]
                for bit in units:
                    # Select the coefficient once per bank. A high zero
                    # rail selects the zero table, both low select nothing.
                    flags = {int(bool(coords*c & bit)) for r, coords in
                             enumerate(coord(column(f, k)) for k in range(4)) if rank_flags[r]}
                    selected = {row for value in flags for row in bank[e, i, value*bit]}
                    dense = add(dense, selected)
                count["dense"] += 1
                for a in names:
                    merged = add(u[a], dense)
                    count["uses"] += 1
                    data = [y | (c << N) for _, y in merged if y < 16]
                    for j in range(2):
                        dest[f, j, a] |= table(j, data)
            incoming.append(dest)
        for idx in out:
            if active:
                l, r = (part[idx] for part in incoming)
                # An extra old map can assert both values of every bit.
                # Its all-high contribution maximizes the majority.
                out[idx] |= l | r
                count["loose votes"] += len(l ^ r)
    return out


def check(found, truth, exact):
    for idx, rows in found.items():
        assert rows <= truth[idx]
        if exact:
            assert rows == truth[idx]
        count["tables"] += 1
        count["missing rows"] += len(truth[idx] - rows)


def delete(bank, seed):
    if not seed:
        return bank
    # Include complete erasure and asymmetric partial source states.
    return {(e, i, a): {(h, x) for h, x in rows
                        if seed < 8 and (a+5*i+e+3*h+seed) % 8 >= seed}
            for (e, i, a), rows in bank.items()}


def run():
    assert all(back(change(x)) == change(back(x)) == x for x in range(16))
    for rank in range(4):
        flags = [int(r == rank) for r in range(4)]
        fine = (0, 1, 15, 14)
        coarse = (0, 2, 15, 13)
        start = source(rank, identity, fine)
        mid = source(rank, change, coarse)
        bad = source(rank, change, coarse, translate=False)
        count["wrong basis"] += sum(bad[k] != mid[k] for k in mid)
        if rank == 2:
            empty = [start[0, 0, a] for a in (1, 2)]
            assert not any(empty) and mid[0, 0, 1]
            assert not add(*empty)
            onto = [start[1, 0, a] for a in (1, 2)]
            assert all(v >= 16 for rows in onto for _, v in rows)
            assert {(h, v) for h, v in mid[0, 0, 1] if v < 16} == add(*onto)
            assert start[0, 0, 0] != set()
            count["failed shortcut"] += 1
        for before in range(9):
            entered = convert(delete(start, before), fine, coarse, change, flags, True)
            check(entered, mid, before == 0)
            for lost in range(9):
                returned = convert(delete(entered, lost), coarse, fine, back, flags, True)
                check(returned, start, before == lost == 0)
                count["round trips"] += 1
        dark = convert(start, fine, coarse, change, [0]*4, False)
        assert not any(dark.values())
    assert count["uses"] == len(names)*count["dense"] and count["loose votes"]
    assert count["wrong basis"]
    print(dict(count))


if __name__ == "__main__":
    run()
