"""All residual single-guard-edge possibilities on three data edges.

Read probabilities range independently over {0, 1/2, 1} when not forced.
No assumption of a symmetric circuit or conditional independence.
"""
from itertools import product, permutations, combinations
from fractions import Fraction as F
from math import factorial


def increasing(n):
    words = range(1 << n)
    for y in product((0, 1), repeat=1 << n):
        if all(y[x] <= y[x | (1 << i)] for x in words for i in range(n)):
            yield y


def effects(y, i):
    bit = 1 << i
    return [y[x | bit]-y[x & ~bit] for x in range(len(y))]


def test():
    words = range(8)
    ex = [(None, y) for y in increasing(3)]
    for f in range(3):
        small = tuple(increasing(2))
        for lo, hi in product(small, repeat=2):
            y = []
            for x in words:
                z = ((x >> (f+1)) << f) | (x & ((1 << f)-1))
                y.append((hi if x & (1 << f) else lo)[z])
            ex.append((f, tuple(y)))
    assert len(ex) == 128
    counts = [0, 0, 0, 0]
    for f, y in ex:
        delta = [effects(y, j) for j in range(3)]
        support = [i for i in range(3) if any(delta[i])]
        # A_j for constant transcript or for j=f is precisely the
        # presence of different values with j held fixed.
        varied = [any(len({y[x] for x in words if (x >> i) & 1 == b}) > 1
                      for b in (0, 1)) for i in range(3)]
        for r in product((F(0), F(1, 2), F(1)), repeat=3):
            if f is not None and r[f] != 1:
                continue
            J = sum(r[i] for i in range(3) if varied[i] and f in (None, i))
            discard = f is not None and len(support) >= 2
            assert int(discard) <= J
            slope = 0
            if discard:
                positive = [F(0)]*8
                counts[0] += 1
            elif len(support) == 1:
                e = support[0]
                sign = delta[e][0]
                assert sign == 1 or r[e] == 1
                slope = r[e]*sign
                positive = ([(1-r[e])*y[x] for x in words] if sign == 1
                            else [F(1)]*8)
                counts[1 if sign > 0 else 2] += 1
            else:
                positive = list(y)
                counts[3] += 1
            assert all(positive[x] <= positive[x | (1 << j)]
                       for x in words for j in range(3))
            for seed in words:
                proxy = sum(r[i]*delta[i][seed] for i in range(3))
                assert abs(slope-proxy) <= J + 3*discard
            # The triangle vertex action induces every edge permutation.
            for x in words:
                num = 0
                for order in permutations(range(3)):
                    z = sum(((x >> j) & 1) << order[j] for j in range(3))
                    num += positive[z]-(0 if discard else y[z])
                assert F(num, 6) == -slope*F(x.bit_count(), 3)
    return counts


def vertex_action():
    tests = 0
    # For v=4,5 vertex permutations no longer give all edge permutations.
    for v in (4, 5):
        edges = list(combinations(range(v), 2))
        n = len(edges)
        maps = [[edges.index(tuple(sorted((a[i], a[j])))) for i, j in edges]
                for a in permutations(range(v))]
        for x in range(1 << n):
            occ = [0]*n
            for perm in maps:
                for i, j in enumerate(perm):
                    occ[i] += (x >> j) & 1
            assert all(n*s == factorial(v)*x.bit_count() for s in occ)
            tests += n
    return tests


if __name__ == "__main__":
    print("discarded, rising, falling, unchanged", *test())
    print("edge marginals", vertex_action())
