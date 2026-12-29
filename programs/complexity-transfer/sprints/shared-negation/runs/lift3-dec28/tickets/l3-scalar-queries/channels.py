"""One projection change moves six separate symbol channels.
The driver knows words in the input span, the gate operations do not.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

units = (1, 2, 4, 8)
names = (0,) + units
forms = (1, 2, 3, 1, 2, 3)
stats = Counter()


def tape(x):
    a, b, c = (x >> j & 1 for j in range(3))
    return x | ((a ^ b) << 3) | ((a ^ c) << 4) | ((b ^ c) << 5)


def image(w):
    return tuple(1 << ((f & (w >> 4)).bit_count() % 2) for f in forms)


def fixture(proj, keep):
    out = {(e, h): {} for e in units for h in names}
    for e, h, x, z in product(units, names, keep, (0, 1)):
        w = tape(x)
        if not (w ^ e*z ^ h) & proj:
            out[e, h][(w & 15) | (z << 4)] = image(w)
    return out


def corrupt(tab, failed, style, thin):
    def flags(key, values):
        return tuple(style if j == failed else
                     0 if thin and (j+key) % 4 == 0 else v
                     for j, v in enumerate(values))
    return {index: {k: flags(k, v) for k, v in table.items()} for index, table in tab.items()}


@lru_cache(None)
def bit_sum(a, b):
    return ((1 if a & b else 0) |
            (2 if (a & 1 and b & 2) or (a & 2 and b & 1) else 0))


def emit(out, row, bits):
    if row in out:
        bits = tuple(a | b for a, b in zip(out[row], bits))
    out[row] = bits


def add(left, right):
    out = {}
    for x, a in left.items():
        for y, b in right.items():
            emit(out, x ^ y, tuple(bit_sum(u, v) for u, v in zip(a, b)))
    return out


def replace(tab, drop, new, require_all=False):
    dst = {(e, h): {} for e in units for h in names}
    for old, e, z, adjust in product(units, units, (0, 1), (0, 1)):
        fix = add(tab[old, z*e], tab[old, adjust*drop])
        for h in names:
            for row, bits in add(tab[old, h], fix).items():
                if row & 16 or ((row ^ e*z ^ h) & new):
                    continue
                if require_all and not all(bits):
                    continue
                emit(dst[e, h], row | (z << 4), bits)
    return dst


def attach(local, incoming):
    # No availability test on another channel.
    return {index: {row: incoming[index].get(row, (0,)*6) for row in table}
            for index, table in local.items()}


def verify(transmitted, ideal, failed, exact):
    for idx, rows in transmitted.items():
        assert rows.keys() <= ideal[idx].keys()
        if exact:
            assert rows.keys() == ideal[idx].keys()
        for row, flags in rows.items():
            for j, value in enumerate(flags):
                if j == failed:
                    continue
                truth = ideal[idx][row][j]
                assert not (value & ~truth)
                if exact:
                    assert value == truth
                stats["reliable flags"] += 1
                if not value:
                    stats["missing flags"] += 1


for size, thin in ((3, False), (2, True)):
    # A false rank-two guess on the actual rank-three span may have
    # incomplete fibers and different missing rows at different copies.
    path = [sum(items) for items in combinations(units, size)]
    if size == 2:
        path = [3, 5, 6, 10, 12, 9]
    path += path[:1]
    full = {r: fixture(r, range(8)) for r in path}
    for failure, style in product(range(6), range(4)):
        tab = fixture(path[0], range(4)) if thin else full[path[0]]
        tab = corrupt(tab, failure, style, thin)
        for i, (src, dst) in enumerate(zip(path, path[1:])):
            old, new = src & ~dst, dst & ~src
            assert old in units and new in units
            before = tab
            tab = replace(tab, old, new)
            verify(tab, full[dst], failure, not thin)
            if not thin and not style:
                bad = replace(before, old, new, True)
                stats["lost by joint guard"] += sum(len(tab[k])-len(bad[k]) for k in tab)
            local = fixture(dst, [x for x in range(8) if not x & (1 << (i % 3))]) if thin else full[dst]
            tab = attach(local, tab)
            verify(tab, full[dst], failure, not thin)
            stats["changes"] += 1
assert stats["lost by joint guard"] > 0 and stats["missing flags"] > 0
print(dict(stats))
