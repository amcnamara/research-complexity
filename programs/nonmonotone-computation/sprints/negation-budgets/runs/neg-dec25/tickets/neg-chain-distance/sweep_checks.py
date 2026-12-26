"""Exhaust every ordered two-bit list of four masks and check width witnesses."""
from itertools import product, combinations
from controls import increasing, tables


def finite():
    all_tables = tables(2)
    branches = [(a, b) for a in all_tables for b in all_tables
                if all(x <= y for x, y in zip(a, b))]
    count = alternating = 0
    for rules in product(tuple(product((0, 1), range(4))), repeat=4):
        for default in (0, 1):
            g = []
            for x in range(4):
                g.append(next((sign for sign, mask in rules
                               if (x & mask) == (mask if sign else 0)), default))
            assert increasing(g)
            for a, b in branches:
                f = [(a if g[x] else b)[x] for x in range(4)]
                if not increasing(f):
                    continue
                for x in range(4):
                    out = (a if default else b)[x]
                    for sign, mask in reversed(rules):
                        if sign:
                            out &= a[x | mask]
                        else:
                            out |= b[x & ~mask]
                    assert out == f[x]
                count += 1
                alternating += all(old[0] != new[0] for old, new in zip(rules, rules[1:]))
    print("Compatible four-rule cases, including strict alternations", count, alternating)


def width(ks):
    start = 0
    masks = []
    choices = []
    for k in ks:
        positions = range(start, start + k)
        masks.append((k//2, sum(1 << i for i in positions)))
        choices.append([sum(1 << i for i in xs) for xs in combinations(positions, k//2)])
        start += k
    d = sum(k//2 for k in ks)
    a = start - d

    def guard(w, x):
        ts = [(x & block).bit_count() > b for b, block in masks]
        return all(ts) or (w and any(ts))

    def value(w, x):
        j = d if w else a
        return x.bit_count() > j or (x.bit_count() == j and not guard(w, x))

    count = 0
    for choice in product(*choices):
        x = sum(choice)
        assert not guard(1, x) and value(1, x) and not value(0, x)
        forced = 0
        for i in range(start):
            if (x >> i) & 1:
                assert not value(1, x ^ (1 << i))
            else:
                assert guard(1, x | (1 << i))
                forced += 1
        assert forced == a
        count += 1
    print("One-face minimum positives and forced negative positions", ks, count, a)


if __name__ == "__main__":
    assert __debug__
    finite()
    for test in ((3, 3), (3, 5, 3), (5, 5, 5)):
        width(test)
