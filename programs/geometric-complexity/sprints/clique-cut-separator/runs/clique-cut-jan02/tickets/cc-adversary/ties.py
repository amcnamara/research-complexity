"""Exact controls for the product of tied words. No optimization or floating point."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def edges(a):
    return combinations(sorted(a), 2)


def array(weights):
    y = Counter()
    for a, weight in weights.items():
        for e in edges(a):
            y[e] += weight
    return y


def controls():
    r, g, m = 12, 2, 3
    k = 3 * r
    anchors = tuple(range(r))
    neutral = tuple(range(r, 2*r))
    core = set(neutral[:r-m-1])

    def datum(j, i, bit):
        return 2*r + 2*(m*j + i) + bit

    def background(j):
        return [frozenset(a + v) for a in combinations(anchors, j)
                for v in combinations(neutral, r-j)]

    u, w = background(1), background(2)
    mass = 2 * g*g * 2**m * len(u) * len(w)
    law = Counter()
    for layer in (u, w):
        for a in layer:
            law[a] += mass // (2*g*len(layer))
    for j in range(g):
        for bits in product(range(2), repeat=m):
            a = core | {anchors[0]} | {datum(j, i, bit) for i, bit in enumerate(bits)}
            law[frozenset(a)] += (g-1)*mass // (g*g*2**m)
    assert all(len(a) == r for a in law)
    assert sum(law.values()) == mass
    words = [set(anchors) | {datum(j, i, 1) for j, i in enumerate(x)}
             for x in product(range(m), repeat=g)]
    assert all(len(a & s) in (1, 2) for s in words for a in law)
    y = array(law)
    all_edges = tuple(edges(range(k)))

    def degrees(z):
        return [sum(z[e] for e in all_edges if i in e) for i in range(k)]

    def slack(z, s, h, scale):
        return scale - Q(sum(h[i] for i in s), r-1) + sum(z[e] for e in edges(s))

    checks = 0
    d = comb(k, 2)
    # dJ >= d, so these depths fit without constructing the large registered U.
    for b in (2, 11, 37, d - mass.bit_length() - 2):
        scale = mass << b
        assert (scale + 3).bit_length() <= d
        h = [v << b for v in degrees(y)]
        for relation in (-1, 0, 1):
            alt = Counter({a: v << b for a, v in law.items()})
            for i, j in product(range(2), repeat=2):
                a = frozenset(neutral[2:] + ((neutral[0], anchors[0])[i],
                                               (neutral[1], anchors[1])[j]))
                if i+j:
                    assert alt[a] >= 4
                alt[a] += relation * (1 if i == j else -1)
            assert sum(alt.values()) == scale
            assert (min(alt.values()) < 0) == (relation < 0)
            z = array(alt)
            assert min(z.values()) >= 0 and degrees(z) == h
            assert sum(z.values()) == scale * comb(r, 2)
            dist = 0
            for e in all_edges:
                base = (y[e] << b) + 2
                diff = z[e] - (y[e] << b)
                left, right = base + max(diff, 0), 2 + max(-diff, 0)
                assert left - right == z[e] and abs(diff) <= 1
                dist += (left ^ base).bit_count() + (right ^ 2).bit_count()
            assert dist == 4*abs(relation)
            for s in words:
                assert slack(z, s, h, scale) == relation
                checks += 1

    # All possible covers' individual subfamilies on this word product.
    subsets = 0
    for code in range(1, 2**len(words)):
        branch = [s for i, s in enumerate(words) if code >> i & 1]
        sizes = []
        for j in range(g):
            idx = [i for i in range(m) if any(datum(j, i, 1) in s for s in branch)]
            sizes.append(len(idx))
            reps = [next(s for s in branch if datum(j, i, 1) in s) for i in idx]
            group = [a for a in law if any(datum(j, 0, b) in a for b in (0, 1))]
            assert len(group) == 2**m
            for s, t in product(reps, repeat=2):
                val = sum((2*len(a & s)-3)*(2*len(a & t)-3) for a in group)
                assert val == (s == t)*len(group)
        assert len(branch) <= prod(sizes)
        assert len(branch) * 2**sum(2*p < m for p in sizes) <= m**g
        subsets += 1
    print("Exact losses", checks, "nonempty branches", subsets)


if __name__ == "__main__":
    controls()
