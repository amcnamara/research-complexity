"""Finite support, orientation and threshold checks for interlock.md."""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache


def cancellations():
    # The matrix below records signed masses at selected and arbitrary mismatches.
    # Check the transfer without positivity, then the implications with positivity.
    tests = cross = good = 0
    for orientation in product([-1, 1], repeat=2):
        for c in product([-2, -1, 1, 2], repeat=2):
            for a, b, d, f in product(range(-2, 3), repeat=4):
                if orientation[0] != orientation[1] and (b or d):
                    continue
                p = [[a, b], [d, f]]
                u = [a, f]
                g = [sum(e*m for e, m in zip(c, row)) for row in p]
                left = sum(s*t for s, t in zip(orientation, g))
                right = sum(s*t*sum(col) for s, t, col in zip(orientation, c, zip(*p)))
                assert left == right
                tests += 1
                cross += orientation[0] != orientation[1]
                if any(not s*gap <= s*mass <= s*m <= 0
                       for s, gap, mass, row in zip(orientation, g, u, p) for m in row):
                    continue
                if left == 0:
                    assert not any((a, b, d, f))
                good += 1
    return tests, cross, good


def physical():
    # r=3, four triangles on a chain inside nine labels. Use three bits
    # per unsigned field. Minima are over this finite genuine sublist.
    edges = list(combinations(range(9), 2))
    n = len(edges)
    triangles = [set(range(i, i+3)) for i in range(4)]
    atoms = [frozenset(j for j, e in enumerate(edges) if set(e) <= a) for a in triangles]
    groups = [*atoms, frozenset([edges.index((4, 5)), edges.index((5, 6))])]
    masks = [frozenset(t) for t in [(0,), (1, 3), (2,), (3, 5), (1, 4)]]
    cuts = [tuple(2-3*len(S.intersection(e))+6*int(set(e) <= S) for e in edges) for S in masks]
    rows = {tuple(sum((j in a)*w for a, w in zip(atoms, scales)) for j in range(n))
            for scales in product(range(3), repeat=4)}
    columns = set()
    for x in rows:
        for j in set().union(*groups):
            for z in (-1, 0, 1, 4):
                y = x[:j]+(z,)+x[j+1:]
                for c in cuts:
                    lx = sum(a*b for a, b in zip(c, x))
                    assert lx >= 0
                    if lx+c[j]*(z-x[j]) < 0:
                        columns.add((y, c))
                        break
                else:
                    if z < 0:
                        columns.add((y, tuple(int(i == j) for i in range(n))))

    def exterior(x, A):
        return tuple(u for i, u in enumerate(x) if i not in A)

    def slope(x, c, A):
        return sum(c[i]*x[i] for i in A)

    @lru_cache(None)
    def limits(c, A):
        table = {}
        for x in rows:
            outside = exterior(x, A)
            t = slope(x, c, A)
            table[outside] = min(table.get(outside, t), t)
        return table

    def encode(x, offset):
        return tuple((u >> k) & 1 for t in x for u in
                     (max(t, 0)+offset, max(-t, 0)+offset) for k in range(3))

    tally = Counter()
    for j, (y, c) in enumerate(sorted(columns)):
        # Change order and overlap at the column. Neighborhoods need not
        # partition the edges and the chain has distance-two collisions.
        menu = groups[j % len(groups):] + groups[:j % len(groups)]
        if j % 2:
            menu = menu[:-1]
        near = [set(i for i, A in enumerate(menu) if A & B) for B in menu]
        extended = [frozenset().union(*(menu[t] for t in s)) for s in near]
        Y = encode(y, j % 2)
        for x in sorted(rows):
            X = encode(x, 1-j % 2)
            changed = {k for k in range(n) if x[k] != y[k]}
            incidence = any(changed <= A for A in menu)
            signal = {}
            for i, A in enumerate(menu):
                u = limits(c, A)[exterior(x, A)]
                v = limits(c, A).get(exterior(y, A), slope(y, c, A)+1)
                assert slope(x, c, A) >= u and slope(y, c, A) < v
                # For this finite check use an explicit transcript in place
                # of small formulas. First compare the low threshold bit.
                if (u-v) % 2:
                    continue
                # Row sends decoded group digits. Column finds a differing
                # value, or else the disagreement must be in the threshold.
                e = next((k for k in sorted(A) if x[k] != y[k]), None)
                if e is None:
                    assert u != v
                    continue
                bit = next(k for k in range(6*e, 6*e+6) if X[k] != Y[k])
                signal[i] = bit
            elected = [i for i in signal if not any(t < i and near[t] & near[i] for t in signal)]
            assert len(set(signal[i] for i in elected)) == len(elected)
            price = sum(int(u != v) * all(signal[i] != k for i in elected)
                        for k, (u, v) in enumerate(zip(X, Y)))
            assert price == sum(u != v for u, v in zip(X, Y))-len(elected)
            tally["pairs"] += 1
            if not incidence:
                continue
            assert elected == [min(signal)]
            i = elected[0]
            U = extended[i]
            assert changed <= U
            t = limits(c, U)[exterior(x, U)]
            assert t == limits(c, U)[exterior(y, U)]
            a, b = slope(x, c, U)-t, t-slope(y, c, U)-1
            assert min(a, b) >= 0
            assert 1+a+b == sum(c[k]*(x[k]-y[k]) for k in changed)
            tally["covered"] += 1
            tally["multiple"] += int(len(signal) > 1)
            tally["enlargement used"] += int(not changed <= menu[i])
            tally["tie"] += int(sum(t*h for t, h in zip(x, c)) == 0)
            tally["negative entry"] += int(min(y) < 0)
            tally["zero"] += int(not any(x))
    assert all(u > 0 for u in tally.values())
    return dict(tally)


if __name__ == "__main__":
    print("Orientation, crossing, inequalities", cancellations())
    print("Triangle comparisons", physical())
