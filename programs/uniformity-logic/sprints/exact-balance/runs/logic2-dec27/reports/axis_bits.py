"""Finite checks for the first-column comparison bit. Pure Python 3."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial


def drop(before, after, wraps):
    return int(wraps) + int(before) - int(after)


def local():
    tests = jumped = early = 0
    for s in range(1, 25):
        for i, j, a in product(range(s), repeat=3):
            if j and j <= i:
                continue
            b = drop(i <= a, j <= a, not j)
            assert b == int(i <= a and (j == 0 or a < j))
            if i == a:
                assert b == 1
            if i < a and (not j or a < j):
                assert b == 1
                if not j:
                    early += 1
                else:
                    jumped += 1
            tests += 1
    # An arbitrary bit column can have a negative drop until propagation.
    assert drop(False, True, False) == -1
    print("local moves, skipped anchors, early wraps", tests, jumped, early)


def axes():
    total = patterns = 0
    for s in range(1, 9):
        order = tuple(range(s))
        for v in permutations(order):
            total += 1
            if all(not j or i < j for i, j in enumerate(v)):
                assert v == order[1:] + (0,)
        for col in product((False, True), repeat=s):
            ds = [drop(col[i], col[(i+1) % s], i+1 == s) for i in range(s)]
            assert sum(ds) == 1
            legal = col[0] and min(ds) >= 0
            assert legal == (col == tuple(sorted(col, reverse=True)) and any(col))
            if legal:
                assert ds.count(1) == 1
                assert col == tuple(i <= ds.index(1) for i in range(s))
            patterns += 1
    print("permutations, bit strings", total, patterns)


def restrict(rec, removed):
    names, first, bits, ranks = rec
    sub = tuple(a for a in names if a != removed)
    values = sorted({r for a, r in ranks if a != removed})
    return (sub, tuple(a for a in first if a != removed),
            tuple((x, y, b) for x, y, b in bits if removed not in (x, y)),
            tuple((a, values.index(r)) for a, r in ranks if a != removed))


def mixtures():
    # In each sample the columns use different name permutations.
    # Compare the induced observations, dropping absolute ranks and unused names.
    # The vertical step in each column is cyclic. Horizontal steps keep row.
    checks = branches = mixed = 0
    for s in range(2, 5):
        observed = tuple(range(s+2))
        tables = {}
        uncertain = {}
        for order in permutations(range(s)):
            for rest in permutations(range(s)):
                row = order + rest
                first = tuple(sorted(range(s), key=row.__getitem__))
                weight = 1 + (order[0] + 3*rest[1]) % 5
                v = {x: first[(row[x]+1) % s] for x in first}
                cells = {}
                for a in observed:
                    choices = [x for x in first
                               if drop(row[x] <= row[a], row[v[x]] <= row[a], row[v[x]] == 0)]
                    assert len(choices) == 1 and row[choices[0]] == row[a]
                    cells[a] = choices[0]
                for l in range(5):
                    for names in combinations(observed, l):
                        xs = tuple(sorted(set(names).intersection(first)))
                        bits = tuple((x, a, int(row[x] <= row[a])) for x in xs for a in names)
                        labels = sorted({row[cells[a]] for a in names})
                        ranks = tuple((a, labels.index(row[cells[a]])) for a in names)
                        key = (names, xs, bits, ranks)
                        tables.setdefault(names, Counter())[key] += weight
                        uncertain.setdefault(key[:3], set()).add(ranks)
                        branches += 1
        mixed += sum(len(choices) > 1 for choices in uncertain.values())
        assert sum(tables[()].values()) >= factorial(s)**2
        for names, law in tables.items():
            for x in names:
                smaller = tuple(y for y in names if y != x)
                actual = Counter()
                for rec, mass in law.items():
                    actual[restrict(rec, x)] += mass
                assert actual == tables[smaller]
                checks += 1
    assert mixed
    print("mixture observations, deletion tests, ambiguous projections", branches, checks, mixed)


if __name__ == "__main__":
    local()
    axes()
    mixtures()
