"""Exact covered projections, invariant perturbations and actual refinements."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ge-order-peak"))
from gaps import ordinary, split


def ranks(m, k, last):
    # The m=2^(k+1)-1 case permits the initial exponent width-1.
    poly = {(m,): 1}
    yield {(): 1}
    for t in range(1, k+1):
        width = last << (k-t)
        slices = [split(poly, i, width) for i in range(1, t+1)]
        poly = {}
        for a in set().union(*slices):
            values = {p.get(a, 0) for i, p in enumerate(slices, 1) if a[i] < width}
            assert len(values) == 1 and a[0] >= width-1
            poly[a] = values.pop()
        yield ordinary(poly)


def bits(m):
    return {e: 1 << i for i, e in enumerate(combinations(range(m), 2))}


def character(edges, index):
    support = neg = 0
    for a, b in edges:
        bit = index[min(a, b), max(a, b)]
        support |= bit
        if a > b:
            neg |= bit
    return support, neg


def walsh(v):
    stride = 1
    while stride < len(v):
        for j in range(0, len(v), 2*stride):
            for i in range(j, j+stride):
                v[i], v[i+stride] = v[i]+v[i+stride], v[i]-v[i+stride]
        stride *= 2


def covered(m, k, last):
    # Moments have common denominator m!. Build them separately for all
    # row sets from all labeled orders. Test every overlap, including zeros.
    index = bits(m)
    mom = {}
    for t, law in enumerate(ranks(m, k, last)):
        for A in combinations(range(m), t):
            pairs = [(i, j) for i, j in index if i in A or j in A]
            v = [0]*(2**len(pairs))
            for pos in permutations(range(m)):
                w = law.get(tuple(sorted(pos[i] for i in A)), 0)
                if w:
                    b = sum(1 << z for z, (i, j) in enumerate(pairs) if pos[i] > pos[j])
                    v[b] += w
            walsh(v)
            assert v[0] == factorial(m)
            masks = [0]
            for e in pairs:
                masks += [a | index[e] for a in masks]
            for a, b in zip(masks, v):
                assert mom.setdefault(a, b) == b
    return mom


def orbit(m, edges):
    # Add the density given by the average over relabeled sign products.
    index = bits(m)
    h = Counter()
    for v in permutations(range(m)):
        a, b = character(((v[x], v[y]) for x, y in edges), index)
        h[a] += (-1)**b.bit_count()
    assert h and all(h.values()) and 0 not in h
    for A in combinations(range(m), 2):
        f = sum(bit for (x, y), bit in index.items() if x in A or y in A)
        assert all(a & ~f for a in h)
    return h


def projection(m, moment):
    index = bits(m)

    @cache
    def raw(box):
        if any((b, a) in box for a, b in box):
            return Q(0)
        a, b = character(box, index)
        f, total = a, 0
        while True:
            c = moment.get(f, 0)
            total += -c if (b & f).bit_count() % 2 else c
            if not f:
                break
            f = (f-1) & a
        return Q(total, factorial(m)*2**a.bit_count())

    def deleted(box):
        return raw(box) - sum(raw(box | frozenset((v, y) for y in range(m) if y != v))
                              for v in range(m))
    return raw, deleted


def triangles(labels):
    if len(labels) < 3:
        return
    for u, v in (labels[:2], labels[:2][::-1]):
        rest = labels[2:]
        for child in triangles((u,)+rest):
            yield child | {(u, v)}
        for w in rest:
            yield frozenset({(u, v), (v, w), (w, u)}
                            | {(w, y) for y in rest if y != w})


def placed(n, m, deleted, W):
    # Relabel the internal tournaments by increasing leader labels.
    total = count = 0
    for lead in combinations(range(n), m):
        inner = {v: i for i, v in enumerate(lead)}
        for tail in permutations(sorted(set(range(n))-set(lead))):
            count += 1
            if any(x not in inner and (y in inner or tail.index(x) > tail.index(y))
                   for x, y in W):
                continue
            total += deleted(frozenset((inner[x], inner[y]) for x, y in W
                                       if x in inner and y in inner))
    return total / count


def seven():
    m, n = 7, 9
    mom = covered(m, 2, 2)
    orbit7 = orbit(m, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (4, 6)])
    assert not set(mom).intersection(orbit7)
    print("covered frequencies", len(mom), "new frequencies", len(orbit7))
    square_cycle = frozenset([(0, 1), (1, 2), (2, 3), (3, 0),
                              (4, 5), (5, 6), (6, 4)])
    tests = list(triangles(tuple(range(5))))
    assert len(tests) == 22
    responses = []
    for c in (0, 1, -1200):
        full = dict(mom)
        full.update({h: c*w for h, w in orbit7.items()})
        raw, deleted = projection(m, full)
        assert raw(frozenset()) == deleted(frozenset()) == 1
        for size in range(3, 6):
            assert sum(deleted(W) for W in triangles(tuple(range(size)))) == int(size == 5)
        mean = sum(placed(n, m, deleted, W) for W in tests)
        assert mean == Q(1, 6)  # all five of the named labels must enter
        responses.append(placed(n, m, deleted, square_cycle))
        print("orbit multiplier", c, "placed deficit", mean, "placed cycle test", responses[-1])
    assert len(set(responses)) == 3


def nine():
    # A direct perturbation of the previous exact-cutoff triangle + two stars.
    h = orbit(9, [(i, i+j) for i in (0, 3, 6) for j in (1, 2)])
    raw, deleted = projection(9, h)
    W = frozenset([(0, 1), (1, 2), (2, 0), (3, 4), (3, 5), (6, 7), (6, 8)])
    assert deleted(frozenset()) == 0
    assert raw(W) and deleted(W)
    print("three-wedge change before/after deletion", raw(W), deleted(W))


if __name__ == "__main__":
    seven()
    nine()
