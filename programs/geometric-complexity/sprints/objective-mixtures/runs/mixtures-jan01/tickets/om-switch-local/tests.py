"""Finite target-only checks. There is no implementation of the external graph."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def loss(s, t, hits):
    h = s + 1 - t + hits
    return (h - 1) * (h - 2) // 2


def scaled_word(r, edges, s, t, bits):
    return [2*t*(1-s) + r*(s-t)*(bits[i]+bits[j]) + r*(r-1)*bits[i]*bits[j]
            for i, j in edges]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def small_sizes(r):
    k = 3*r
    edges = list(combinations(range(k), 2))
    checks = 0
    for mask in combinations(range(k), r):
        # Direct u_A on the projected coordinate units: t v_i for r=1,
        # or negative label-pair units for r>=2.
        slots = [int(i in mask) for i in range(k)] if r == 1 else [
            int(i in mask and j in mask) for i, j in edges]
        for s, t in product(range(2), repeat=2):
            for bits in product(range(2), repeat=k):
                direct = loss(s, t, sum(bits[i] for i in mask))
                b = ([loss(s, t, bit) for bit in bits] if r == 1 else
                     scaled_word(r, edges, s, t, bits))
                assert dot(slots, b) == max(1, r*(r-1)) * direct
                checks += 1
    print("slots", r, "entries", checks)


def residual_fixture(r):
    # Three masks with a common pair. u,v are the two tail probabilities.
    k = 3*r
    edges = list(combinations(range(k), 2))
    masks = [set(range(r-1)) | {i} for i in range(r-1, r+2)]
    points = [[int(i in a and j in a) for i, j in edges] for a in masks]
    upper = 1 << ((12*r + 2)**2 - 1).bit_length()
    H = 2*len(edges)*upper
    C = 2*(8*H + 1)
    q = [2, 3, 5]
    directions, rays = [], []
    previous = ray = [0]*len(edges)
    for d, point in zip(q, points, strict=True):
        v = [d*(x-y) for x, y in zip(point, previous, strict=True)]
        ray = [x+C*d*y for x, y in zip(v, ray, strict=True)]
        directions.append(v)
        rays.append(ray)
        previous = point
    rows = []
    for u in [F(0), F(1, 4*C), F(1, 2*C)]:
        for v in sorted({F(0), u/(6*C), u/(3*C)}):
            weight = [1-u, u-v, v]
            assert min(weight) >= 0 and sum(weight) == 1
            w = [dot(weight, z) for z in zip(*points)]
            residue = w
            norms = [max(map(abs, w))]
            for d, direction in zip(q, directions, strict=True):
                residue = [d*y - norms[-1]*x
                           for y, x in zip(residue, direction, strict=True)]
                norms.append(max(map(abs, residue)))
            assert norms == [1, 2*u, 6*v, 0]
            coeffs = [F(norms[i] - C*norms[i+1], prod(q[:i+1])) for i in range(3)]
            assert min(coeffs) >= 0
            assert w == [dot(coeffs, z) for z in zip(*rays)]
            rows.append((weight, coeffs))

    count = negative = 0
    for s, t in product(range(2), repeat=2):
        for bits in product(range(2), repeat=k):
            b = scaled_word(r, edges, s, t, bits)
            assert sum(map(abs, b)) <= H
            pure = [r*(r-1)*loss(s, t, sum(bits[i] for i in a)) for a in masks]
            assert pure == [dot(b, point) for point in points]
            neg = [dot(b, direction) for direction in directions]
            negative += sum(z < 0 for z in neg)
            f = [dot(b, ray) for ray in rays]
            assert min(f) >= 0 and [x > 0 for x in f] == sorted(x > 0 for x in f)
            for weight, coeffs in rows:
                assert dot(weight, pure) == dot(coeffs, f)
                count += 1
    assert negative > 0
    print("residuals", r, "rows", len(rows), "entries", count, "negative steps", negative)


def adverse(r):
    # A direct realization of the padded rows in om-switch/orders.md (2).
    # Label bits are the positive and negative literals, a pin, then zeros.
    k, d = 3*r, r-1
    labels = range(k)
    pin, last = 2*d, k-1
    words = [({pin} | {2*i+1-b for i, b in enumerate(bits)})
             for bits in product(range(2), repeat=d)]
    tight = [a for a in map(frozenset, combinations(labels, r))
             if all(len(a & x) in (1, 2) for x in words)]
    unit = 8*k
    base = Counter({a: unit*(1 << i) for i, a in enumerate(tight)})
    swaps = []
    for i in range(last):
        old = next(a for a in tight if last in a and i not in a
                   and (a - {last}) | {i} in base)
        swaps.append((old, old - {last} | {i}))
    edges = list(combinations(labels, 2))

    def singles(row):
        return [sum(c for a, c in row.items() if i in a) for i in labels]

    def pairs(row):
        return [sum(c for a, c in row.items() if i in a and j in a) for i, j in edges]

    ref = singles(base)
    w0 = pairs(base)
    order = sorted(range(len(edges)), key=w0.__getitem__)
    assert len(set(w0)) == len(edges)
    tied = {}
    T = tight[0]
    singleton = []
    for i in range(d):
        word = {pin} | {2*j + int(i != j) for j in range(d)}
        singleton.append(scaled_word(r, edges, 0, 1, [int(z in word) for z in labels]))
    for bits in product(range(2), repeat=d):
        chosen = frozenset(i for i, b in enumerate(bits) if b)
        A = frozenset({2*i for i in chosen} | set(range(pin+1, pin+1+r-len(chosen))))
        change = Counter({A: 1, T: -1})
        for i, (old, new) in enumerate(swaps):
            c = int(i in A) - int(i in T)
            change[old] += c
            change[new] -= c
        row = base.copy()
        row.update(change)
        assert min(row.values()) >= 0 and row.total() == base.total()
        assert singles(row) == ref
        w = pairs(row)
        assert all(w[i] < w[j] for i, j in zip(order, order[1:]))
        entries = [dot(f, w) for f in singleton]
        assert entries == [r*(r-1)*int(i not in chosen) for i in range(d)]
        tied[chosen] = {i for i, entry in enumerate(entries) if not entry}
    separated = 0
    for i, j in combinations(tied, 2):
        if not (i <= j or j <= i):
            assert tied[i] - tied[j] and tied[j] - tied[i]
            separated += 1
    print("padded", r, "subsets", len(tied), "pair slots", len(edges),
          "incomparable pairs", separated)


if __name__ == "__main__":
    small_sizes(1)
    small_sizes(2)
    residual_fixture(3)
    residual_fixture(4)
    adverse(4)
    adverse(5)
