"""Reproducible finite checks for a pair of spoiled endpoints and the size tests."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt
from random import Random

from fill import edges, exposure


def endpoints():
    v = 9
    vertices = range(v)
    all_edges = edges(vertices)
    core = edges(range(6))
    flags = ((0, 2), (1, 2), (1, 3))
    fixed = core.difference(flags, [(0, 1)])
    c = len(fixed)
    optional = sorted(all_edges - core)
    labels = []
    for i, d in product(vertices, range(1, 5)):
        order = [(i + j*d) % v for j in range(3)]
        order += [j for j in vertices if j not in order]
        pos = {x: j for j, x in enumerate(order)}
        labels.append({e: tuple(sorted(pos[x] for x in e)) for e in all_edges})
    assert len(labels) == len(all_edges) == 36
    for endpoint in ((0, 1), (1, 2)):
        assert {next(e for e in all_edges if p[e] == endpoint) for p in labels} == all_edges

    lo, hi = 16, 19
    top = hi - c
    assert (c, len(optional), top) == (11, 21, 8)
    danger = exposure(v, 1, top)
    costs = [max(Fraction(len(labels), comb(len(optional), w - c - i))
                 for i in range(4)) for w in (lo, hi)]
    assert danger + sum(costs) < 1
    outsider = [edges(s) - core for s in combinations(vertices, 5) if max(s) >= 6]
    patterns = [sum(1 << optional.index(e) for e in item) for item in outsider
                if len(item) <= top]

    def unsafe(seq):
        mask = sum(1 << optional.index(e) for e in seq[:top])
        return any(mask & p == p for p in patterns)

    spoiled = sum(unsafe(s) for s in combinations(optional, top))
    assert 0 < spoiled <= comb(len(optional), top) * danger

    def graph(x, seq, t):
        return fixed.union(seq[:t], (e for bit, e in zip(x, flags) if bit))

    def relabel(g, p):
        return frozenset(p[e] for e in g)

    rnd = Random(561)
    seqs = [rnd.sample(optional, len(optional)) for _ in range(1024)]
    good = [s for s in seqs if not unsafe(s)]
    bad = [relabel(graph((1, 1, 1), good[0], lo-c-3), labels[19]),
           relabel(graph((0, 0, 0), good[1], hi-c), labels[24])]
    assert [len(b) for b in bad] == [lo, hi]
    hits = set()
    clean = comparisons = tested = 0
    for h, seq in enumerate(good):
        # For each fixed relabelling a forbidden word can only hit one (x,t).
        contacts = {}
        for x in product(range(2), repeat=3):
            yes = x[0] or x[1] and x[2]
            w = lo if yes else hi
            t = w-c-sum(x)
            g = graph(x, seq, t)
            assert len(g) == w
            assert (edges((0, 2, 3, 4, 5)) <= g or edges((1, 2, 3, 4, 5)) <= g) == yes
            incidence = 0
            for j, p in enumerate(labels):
                z = relabel(g, p)
                incidence += ((0, 1) in z) + ((1, 2) in z)
                if z == bad[1 - yes]:
                    key = (j, yes)
                    assert key not in contacts
                    contacts[key] = (x, t)
                tested += 1
            assert incidence == 2*w
        if contacts:
            hits.add(h)
            continue
        clean += 1
        # Any monotone integer cut staying above the lower yes score or
        # below the upper no score at its required endpoint must work.
        for left in range(4):
            j = lo - c - left
            for x in product(range(2), repeat=3):
                y = sum(x)
                if y < left:
                    continue
                lower, middle, upper = (graph(x, seq, z)
                                        for z in (lo-c-y, j, hi-c-y))
                assert lower <= middle <= upper
                assert len(lower) == lo and len(upper) == hi
                yes = x[0] or x[1] and x[2]
                for cut in range(top+2):
                    if (lo-c-y >= cut if yes else hi-c-y < cut):
                        assert (j >= cut) == yes
                        comparisons += 1
    assert clean and {0, 1} <= hits
    print("risk, endpoint terms", danger, *costs)
    print("unsafe top sets", spoiled, "of", comb(21, 8))
    print("safe samples, hit, clean, rows, comparisons",
          len(good), len(hits), clean, tested, comparisons)


def panels():
    # Choose the number of panels to reduce the initial core order.
    cases = 0
    for h, q, voting in product(range(1, 261), range(24), (False, True)):
        p = 6 * ((1 << q)-1) + 1 if voting else 1 << q
        t = 1 + isqrt((p-1)//(3*h))
        a = (p+t-1)//t
        assert (t-1)**2 * (3*h) < p <= t*t*(3*h)
        assert a*t >= p
        u = a + 3*h*t
        assert max(3*h, 1) < u
        # u <= 1 + 3h + 2 sqrt(3h P).
        assert (u - (1+3*h))**2 <= 12*h*p
        for l in (h, 3*h):
            assert 1 <= a + l*t - h
            assert p*l <= comb(a + l*t, 2)
        cases += 1
    print("panel choices", cases)


if __name__ == "__main__":
    endpoints()
    panels()
