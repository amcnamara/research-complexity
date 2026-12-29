"""Exhaustive small tests of the hidden-name probes and path invariant."""
from collections import Counter
from itertools import combinations, product
from physical import model


def essential(table):
    k = len(table).bit_length()-1
    return [j for j in range(k)
            if any(x != table[i ^ (1 << (k-1-j))] for i, x in enumerate(table))]


def rows(m):
    for k in range(3):
        for names in combinations(range(1, m+1), k):
            for table in product((0, 1), repeat=2**k):
                yield names, table


def bit(mask, a):
    return mask >> (a-1) & 1


def split_tests(m):
    count = trials = 0
    for row in rows(m):
        names, table = row
        slots = essential(table)
        if not slots:
            continue
        if len(slots) == 1:
            for target in range(1 << m):
                reply = model.value(row, lambda a: bit(target, a))
                assert (reply ^ table[0]) == bit(target, names[slots[0]])
            continue
        splits = 0
        for selector in range(1 << m.bit_length()):
            def part(a):
                return (a & selector).bit_count() % 2

            # Four observations on words constant on each part.
            tab = [model.value(row, lambda a: v[part(a)])
                   for v in product((0, 1), repeat=2)]
            separated = len(essential(tab)) == 2
            assert separated == (part(names[0]) != part(names[1]))
            if not separated:
                continue
            splits += 1
            for j in (0, 1):
                base = next(c for c in (0, 1) if tab[c << j] != tab[(c << j) ^ (2 >> j)])
                for target in range(1 << m):
                    # A single reply after separation.
                    y = model.value(row, lambda a: bit(target, a) if part(a) == j else base)
                    actual = next(a for a in names if part(a) == j)
                    assert y ^ tab[base << j] == bit(target, actual)
                    count += 1
        assert 2*splits == 1 << m.bit_length()
        for u in range(1 << m):
            if not any(bit(u, a) for a in names):
                continue
            # Resample inside the public set, keeping the rest fixed.
            hits = 0
            for x, y in product(range(1 << m), repeat=2):
                z = (x & ~u) | (y & u)
                hits += model.value(row, lambda a: bit(x, a)) != model.value(
                    row, lambda a: bit(z, a))
            assert 4*hits >= 1 << (2*m)
            trials += 1
    print("isolated membership probes", count, "whole probability tests", trials)


def small():
    m = 2
    all_rows = list(rows(m))
    supports = {r: sum(1 << (r[0][j]-1) for j in essential(r[1])) for r in all_rows}
    domain = range(1 << m)
    values = {r: [model.value(r, lambda a: bit(x, a)) for x in domain] for r in all_rows}
    tested = valid = exits = ignored = 0
    for layout in product(all_rows, repeat=2*m):
        use = Counter(a for names, _ in layout for a in names)
        if max(use.values(), default=0) > 2:
            continue
        tested += 1
        ignored += any(len(essential(tab)) < len(names) for names, tab in layout)
        maps = [tuple(sum(values[row][x] << i for i, row in enumerate(side))
                      for x in domain) for side in (layout[:m], layout[m:])]
        s, p = maps
        # Every maximal segment without repeated vertices, even off promise.
        paths = []
        for x in domain:
            path = [x]
            while p[s[path[-1]]] == path[-1] and s[path[-1]] not in path:
                path.append(s[path[-1]])
            if len(path) > 1:
                paths.append(path)
                valid += (x == p[0] == 0)
        u = (1 << m)-1
        for r in range(1, 4):
            v = sum(1 << i for i in range(m)
                    if supports[layout[i]] & u and supports[layout[m+i]] & u)
            assert (v & ~u) == 0
            use_both = sum((supports[layout[j]] & u).bit_count() == 2
                           for j in range(2*m) if v >> (j % m) & 1)
            assert use_both <= 2*(u.bit_count()-v.bit_count())
            u = v
            assert sum(bool(supports[t] & u) for t in layout) <= 2*u.bit_count()
            for path in paths:
                if len(path) <= r:
                    continue
                start = path[r]
                for j in range(r, len(path)):
                    if (start ^ path[j]) & ~u:
                        assert j+r >= len(path)
                        exits += 1
                        break
                for y in domain:
                    if (start ^ y) & ~u == 0:
                        assert all(values[t][start] == values[t][y]
                                   for t in layout if supports[t] & u == 0)
    print("pairs of maps", tested, "ignored slots present", ignored,
          "valid sources", valid, "observed exits", exits)


def clock():
    for k, n in [(1, 4096), (3, 64), (6, 256)]:
        d = model.Layout(k, n)
        _, long, short = model.complete(d, range(n))
        for mode, pairs in enumerate((long, short)):
            records = d.records(pairs)
            keep = set(range(1, d.m+1))
            for _ in range(2):
                keep = {a for a in keep if all(
                    any(b in keep for b in records.get((h, a), model.ZERO)[0])
                    for h in range(2))}
            assert len(keep) <= d.C+k*(k+1)//2+mode
            print("clock", k, "short", mode, "survivors", len(keep))


if __name__ == "__main__":
    split_tests(4)
    small()
    clock()
