"""Integer support tables on distinct prices and translated points.
For small cases enumerate the positive rectangles by intersections of rows.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def plus(x, y):
    return tuple(a+b for a, b in zip(x, y, strict=True))


def max_mass(table, ncols):
    # Every positive rectangle extends to the set of all columns common
    # to its rows and then all rows positive throughout these columns.
    full = (1 << ncols) - 1
    cols = {full}
    for mask in table:
        cols.update({z & mask for z in cols})
    best = 0
    for z in cols - {0}:
        total = 0
        for mask, weights in table.items():
            if z & mask == z:
                total += sum(w for c, w in weights.items() if z & (1 << c))
        best = max(best, total)
    return len(cols - {0}), best


def trial(p, m, edges, kind, enumerate_rects):
    grid = list(product(range(m), repeat=2))
    edges = sorted(edges)
    d = len(edges)
    labels = range(p)
    words = list(product(range(2), repeat=m))
    offset = p + 2*p*m
    n = offset + m*m
    atoms = {}
    for j, x, y in product(labels, words, words):
        s = tuple(int(i == j) for i in labels)
        atoms[j, x, y] = (s + tuple(t*u for t in s for u in x+y)
                          + tuple(x[a]*y[b] for a, b in grid))
    # Include a point outside the convex hull of atoms, tight in every mask.
    extra = (-2,)*p + (-1,)*(2*p*m) + (0,)*(m*m)
    outer = list(atoms.values()) + [extra]
    gap = 10**18
    h0 = tuple((-1)**i * (3*i+1) for i in range(offset)) + (0,)*(m*m)
    addition = [h0]
    for t, e in enumerate(edges):
        h = list(h0)
        if kind == "simplex":
            h[offset + grid.index(e)] = -gap
        else:
            h[offset + grid.index(e)] = 1
            if t+1 < d:
                h[offset + grid.index(edges[t+1])] = -gap-t
        addition.append(tuple(h))

    # A missing coordinate permits two decompositions of each chosen sum.
    if d < m*m:
        u = [0]*n
        u[offset + next(i for i, e in enumerate(grid) if e not in edges)] = 11
        addition += [plus(h, u) for h in addition]
        outer += [plus(z, u) for z in outer]
    order = lambda h: tuple(h[offset+grid.index(e)] for e in edges)
    v = min(reversed(addition), key=order)
    columns = [plus(z, v) for z in atoms.values()]
    assert len(set(columns)) == len(columns)
    sums = Counter(plus(z, h) for z in outer for h in addition)
    if d < m*m:
        assert all(sums[c] >= 2 for c in columns)
    if kind == "simplex" and d >= 2:
        minima = [{h for h in addition if h[offset+grid.index(e)] == -gap} for e in edges]
        assert sum(map(len, minima)) == len(set.union(*minima))

    # Integer multiple of each truncated price. No rounding near ties.
    base = 2 + d*(2*gap+d)
    denom = 2**((2*m+1)*p)
    weights, positives = defaultdict(Counter), {}
    raw = 0
    for t, (a, b) in enumerate(edges):
        for bits in product(range(2), repeat=p*(a+b+1)):
            pref = [bits[j*(a+b+1):(j+1)*(a+b+1)] for j in labels]
            w = [0]*n
            for i, (r, s) in enumerate(edges[:t+1]):
                mult = base**(t-i)
                w[offset + grid.index((r, s))] -= mult
                for j, q in enumerate(pref):
                    u = 1-q[r] if r < a else (1-q[a+s] if s < b else q[-1])
                    if u == 0:
                        w[j] -= mult
                        w[p+2*m*j+r] += mult
                        w[p+2*m*j+m+s] += mult
            w = tuple(w)
            raw += 1
            if w not in positives:
                value = dot(w, v)
                assert max(dot(w, z) for z in outer) == 0
                assert max(dot(w, z) for z in addition) == value
                if enumerate_rects:
                    assert max(dot(w, z) for z in sums) == value
                positives[w] = tuple(value-dot(w, z) for z in columns)
            for c, (j, x, y) in enumerate(atoms):
                q = pref[j]
                if x[:a]+y[:b] == q[:-1]:
                    assert positives[w][c] == int(x[a] == y[b] == q[-1])
                    if positives[w][c]:
                        # Other labels' suffixes all lead to this observation.
                        weights[w][c] += 2**((2*m-a-b)*(p-1))
    assert 4*sum(sum(v.values()) for v in weights.values()) == p*d*denom
    result = [p, m, d, kind, raw, len(positives), len(sums)]
    if enumerate_rects and d:
        table = defaultdict(Counter)
        for w, slacks in positives.items():
            mask = sum(1 << c for c, z in enumerate(slacks) if z > 0)
            table[mask].update(weights[w])
        count, best = max_mass(table, len(columns))
        assert Q(best, denom) <= Q(9, 8)*(1-Q(1, 2**p))
        result += [count, Q(best, denom)]
    print(*result)


if __name__ == "__main__":
    square = list(product(range(2), repeat=2))
    print("p m |E| addition raw prices sums [intersections max-mass]")
    for p, m, edges in [(1, 1, []), (1, 1, [(0, 0)]), (3, 1, [(0, 0)]),
                        (2, 2, [(1, 1)]), (2, 2, [(0, 1), (1, 0)]),
                        (1, 2, square), (2, 2, square)]:
        for kind in ("simplex", "chain"):
            trial(p, m, edges, kind, True)
    star = [(1, b) for b in range(3)]
    for edges in (star, star + [(2, 0)], list(product(range(3), repeat=2))):
        trial(2, 3, edges, "chain", False)
