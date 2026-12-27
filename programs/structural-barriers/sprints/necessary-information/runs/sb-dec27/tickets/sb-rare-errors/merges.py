"""Exhaust the soundness control at three bits and one allowed omission."""

from collections import defaultdict
from functools import cache
from itertools import product

from scan import audit


def graph(half):
    """Forget the first two positions after exact comparison. On even
    addresses also require cell zero, which odd addresses skip. Require
    all remaining cells in the requested half of the table to be one.
    """
    g = [0, 1]

    def put(wire, lo, hi):
        g.append((wire, lo, hi))
        return len(g)-1

    @cache
    def tail(saved, a, b):
        def last(x):
            return put(5, int(x == 0 and a), int(x == 1 and b))
        return last(saved) if half else put(2, last(0), last(1))

    @cache
    def scan(saved, j, a, b):
        if j == 8:
            return tail(saved, a, b)
        lo = scan(saved, j+1, a and j >= 4, b and j < 4)
        hi = scan(saved, j+1, a, b)
        return put(6+j, lo, hi)

    @cache
    def before(valid):
        if half:
            return put(2, scan(0, 1, valid, valid), scan(1, 1, valid, valid))
        return scan(None, 1, valid, valid)

    def pairs(j, z):
        if j == 2:
            valid = z % 4 == z//4
            return before(valid) if z & 1 else put(6, before(False), before(valid))
        lo, hi = pairs(j+1, z), pairs(j+1, z | (1 << j))
        a, b = pairs(j+1, z | (4 << j)), pairs(j+1, z | (5 << j))
        return put(j, put(j+3, lo, a), put(j+3, hi, b))

    start = pairs(0, 0)
    audit(3, g, start, 1)
    return g, start


def check(half):
    g, start = graph(half)
    past = {start: 0}
    for v in range(start, 1, -1):
        if v not in past:
            continue
        j, lo, hi = g[v]
        for w in (lo, hi):
            past[w] = past.get(w, 0) | past[v] | 1 << j

    def path(v, x, i, table):
        bits = x | i << 3 | table << 6
        while v >= 2:
            yield v
            w, lo, hi = g[v]
            v = hi if bits >> w & 1 else lo
        yield v

    exits = defaultdict(set)
    for v in past:
        if v < 2 or g[v][0] < 6:
            continue
        for table in range(256):
            w = next(j for j in path(v, 0, 0, table) if j < 2 or g[j][0] < 6)
            exits[v].add(w)

    fresh_cache, menu_cache = {}, {}
    accepted, max_group, pairs = 0, 0, 0
    for table in range(256):
        visits = defaultdict(set)
        ones = {j for j in range(8) if table >> j & 1}
        good = set()
        for x, i in product(range(8), repeat=2):
            run = list(path(start, x, i, table))
            assert not run[-1] or (x == i and i in ones)
            if x != i:
                continue
            if run[-1]:
                good.add(i)
            for v in run[:-1]:
                visits[v].add(i)
        if table == 255:
            left, right = (list(path(start, i, i, table)) for i in (0, 1))
            assert left[5+half] == right[4+half] and g[left[5+half]][0] == 7
            assert left[-1] == right[-1] == 1
        accepted += len(good)
        for v in past:
            if v < 2:
                continue
            read = past[v] >> 6
            touched = (past[v] | (past[v] >> 3)) & 7
            groups = defaultdict(set)
            for i in visits[v]:
                if not read >> i & 1:
                    groups[i & ~touched].add(i)
            assert fresh_cache.setdefault((v, table & read), groups) == groups
            for row in groups.values():
                if row & good:
                    assert row <= ones
                    max_group = max(max_group, len(row & good))
                    for i in row & good:
                        for j in row:
                            prefix = list(path(start, j, j, table))
                            suffix = list(path(v, i, i, table))
                            z = ((j | j << 3) & past[v]) | ((i | i << 3) & ~past[v])
                            crossed = list(path(start, z & 7, z >> 3, table))
                            assert crossed == prefix[:prefix.index(v)] + suffix
                            assert crossed[-1] == 1 and z & 7 == z >> 3 == j
                            pairs += 1
            if v not in exits:
                continue
            actual = next(j for j in path(v, 0, 0, table) if j < 2 or g[j][0] < 6)
            for w in exits[v]:
                mask = (past[w] >> 6) & ~read
                offered = {i for i in visits[v]
                           if mask >> i & 1 and list(path(w, i, i, table))[-1]}
                key = (v, w, table & ~mask)
                assert menu_cache.setdefault(key, offered) == offered
                if w == actual:
                    assert offered <= ones
    assert max_group == 4
    print("half-read", half, "accepted", accepted, "largest successful group", max_group,
          "splices", pairs, "outside/exit cases", len(menu_cache))


if __name__ == "__main__":
    check(False)
    check(True)
