"""Exact graph/coordinate checks and a two-dimensional fluctuation experiment."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import exp, lgamma


def cycles(edges):
    # A spanning forest by edge insertion. Every chord gets coefficient +1.
    tree = defaultdict(list)
    basis, slots = [], []
    for i, (a, b) in enumerate(edges):
        stack = [(a, [])]
        seen = set()
        while stack:
            v, path = stack.pop()
            if v == b:
                break
            seen.add(v)
            stack.extend((u, path+[q]) for u, q in tree[v] if u not in seen)
        else:
            tree[a].append((b, i))
            tree[b].append((a, i))
            continue
        assert len(path) % 2
        c = [0] * len(edges)
        c[i] = 1
        for j, q in enumerate(path):
            c[q] = (-1)**(j+1)
        slots.append(i)
        basis.append(c)
    return slots, basis


def inverse(g):
    h = len(g)
    a = [r[:] + [F(i == j) for j in range(h)] for i, r in enumerate(g)]
    for j in range(h):
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(h):
            if i != j:
                a[i] = [x-a[i][j]*y for x, y in zip(a[i], a[j])]
    return [r[h:] for r in a]


def check(edges, weights):
    slots, c = cycles(edges)
    for j, row in enumerate(c):
        assert all(row[q] == (i == j) for i, q in enumerate(slots))
        assert all(sum(a for a, e in zip(row, edges) if v in e) == 0
                   for v in set().union(*edges))
    p = [F(w, sum(weights)) for w in weights]
    g = [[sum(x*y/w for x, y, w in zip(a, b, p)) for a in c] for b in c]
    v = inverse(g)
    b = [[sum(x*y for x, y in zip(row, col))/w
          for col, w in zip(zip(*c), p)] for row in v]
    for i, f in enumerate(b):
        assert sum(w*x for w, x in zip(p, f)) == 0
        for j, z in enumerate(b):
            assert sum(x*y for x, y in zip(f, c[j])) == (i == j)
            assert sum(w*x*y for w, x, y in zip(p, f, z)) == v[i][j]
    return v


def forest_replays():
    edges = list(product(range(3), range(3, 6)))
    graphs = cyclic = pairs = 0
    for k in range(1, len(edges)+1):
        for g in combinations(edges, k):
            v = check(g, list(range(1, k+1)))
            graphs += 1
            cyclic += bool(v)
            pairs += len(v)**2
    print("graphs, cyclic, covariance entries", graphs, cyclic, pairs)


def theta():
    # Two chordless hexagons sharing one edge. No rectangles.
    edges = [(0, 5), (0, 6), (1, 6), (1, 7), (2, 7), (2, 5),
             (0, 8), (3, 8), (3, 9), (4, 9), (4, 5)]
    assert not any(sum({(a, c), (a, d), (b, c), (b, d)} <= set(edges)
                       for c, d in combinations(range(5, 10), 2))
                   for a, b in combinations(range(5), 2))
    v = check(edges, [1]*11)
    assert v == [[F(6, 385), F(-1, 385)], [F(-1, 385), F(6, 385)]]
    _, c = cycles(edges)
    # A profile supported on equal parities. Both axis marginals
    # are exactly uniform but either unit shift is mutually singular.
    good = {(a, b) for a, b in product(range(-5, 5), repeat=2) if (a-b)%2 == 0}
    for j in (0, 1):
        assert all(sum(q[j] == k for q in good) == 5 for k in range(-5, 5))
        assert all((a+(j == 0), b+(j == 1)) not in good for a, b in good)
    # Verify the entire lattice by independent enumeration for small counts.
    for m in range(1, 12):
        level = set()
        for a, b in product(range(2*m+1), repeat=2):
            # Each length-five path alternates a, 2m-a, starting at the shared vertex.
            t = (3*m-a-b, a, 2*m-a, a, 2*m-a, a, b, 2*m-b, b, 2*m-b, b)
            if min(t) >= 0:
                level.add(t)
        predicted = set()
        for x, y in product(range(-m, m+1), repeat=2):
            t = tuple(m+x*f+y*g for f, g in zip(*c))
            if min(t) >= 0:
                predicted.add(t)
        assert predicted == level
    print("overlapping cycles covariance", v)
    # Exact enumeration in the coordinates of both chords. Floating factorial weights.
    for m in (8, 32, 128):
        mass = {}
        logfac = [lgamma(k+1) for k in range(3*m+1)]
        for x, y in product(range(-m, m+1), repeat=2):
            t = tuple(m+x*f+y*g for f, g in zip(*c))
            if min(t) >= 0:
                mass[x, y] = exp(11*logfac[m]-sum(logfac[k] for k in t))
        z = sum(mass.values())
        var = sum(w*x*x for (x, y), w in mass.items()) / (z*11*m)
        cross = sum(w*x*y for (x, y), w in mass.items()) / (z*11*m)
        parity = sum(w*(-1)**(x-y) for (x, y), w in mass.items()) / z
        assert cross < 0
        print("multiplicity, E[x^2]/n, E[xy]/n, parity", m, var, cross, parity)
    assert abs(var-float(v[0][0])) < .0001
    assert abs(cross-float(v[0][1])) < .0001
    assert abs(parity) < 1.e-6


if __name__ == "__main__":
    forest_replays()
    theta()
