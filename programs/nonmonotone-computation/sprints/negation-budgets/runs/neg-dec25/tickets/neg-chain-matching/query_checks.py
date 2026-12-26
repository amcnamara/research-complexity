"""Packed positive gate replay and exact finite counts for queries.md."""

from functools import cache
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial

from checks import Packed, at_least, nullity


def ranks(c, n, wires):
    # Include isolated vertices in the component count. Initially only
    # the diagonal is reachable. All entries in a round use the old table.
    a = [[c.one if i == j else c.zero for j in range(2*n)] for i in range(2*n)]
    marks = []
    for t, x in enumerate(wires):
        i, j = divmod(t, n)
        j += n
        marks.append(c.both(x, a[i][j]))
        left = [c.both(x, row[i]) for row in a]
        right = [c.both(x, row[j]) for row in a]
        a = [[c.either(val, c.either(c.both(left[u], a[j][v]),
                                    c.both(right[u], a[i][v])))
              for v, val in enumerate(row)] for u, row in enumerate(a)]
    return at_least(c, marks)


class Dual:
    def __init__(self, c):
        self.zero, self.one = c.one, c.zero
        self.either, self.both = c.both, c.either


def clipped(n):
    edges = list(product(range(n), repeat=2))
    bits = n*n
    c = Packed(bits)
    dual = Dual(c)
    maximum = (n-1)**2
    d = [nullity(n, (e for j, e in enumerate(edges) if (x >> j) & 1))
         for x in range(1 << bits)]

    @cache
    def fixed(removed):
        table = ranks(c, n, [c.zero if (removed >> j) & 1 else z
                             for j, z in enumerate(c.inputs)])
        for x in range(1 << bits):
            assert sum((val >> x) & 1 for val in table[1:]) == d[x & ~removed]
        return table

    @cache
    def decode(e, removed, a, b):
        table = fixed(removed)
        if b == a:
            v = [fixed(removed | (1 << j))[a] for j in range(bits)]
        else:
            v = [decode(e, removed | (1 << j), a, b-1) for j in range(bits)]
        v[e] = dual.zero
        low = ranks(dual, n, v)
        out = c.zero
        for t in range(1, bits+1):
            out = c.either(out, c.both(table[t], low[t]))
        return c.either(table[b+1], c.both(table[a], out))

    cases = 0
    for a in range(maximum+1):
        for b in range(a, maximum+1):
            for e in range(bits):
                output = decode(e, 0, a, b)
                for x, dx in enumerate(d):
                    expected = dx > b or (dx >= a and d[x & ~(1 << e)] < dx)
                    assert bool((output >> x) & 1) == expected
                    cases += 1
    print(f'clipped n={n} bits_checked={cases} restrictions={fixed.cache_info().currsize} '
          f'nodes={decode.cache_info().currsize} gates={c.gates}')


def subset_counts(counts, bits):
    for i in range(bits):
        step = 1 << i
        for x in range(len(counts)):
            if x & step:
                counts[x] += counts[x ^ step]


def paired(r):
    # Retain all boundary cells, which maximizes the fall probability for
    # each restriction of the inner grid. Count fitting permutations and
    # fitting cycles by the subset transform. Every chord choice is counted.
    bits = r*r
    matches, cycles = [[0] * (1 << bits) for _ in range(2)]
    orders = list(permutations(range(r)))
    for p in orders:
        matches[sum(1 << (i*r+j) for i, j in enumerate(p))] += 1
        for u in orders:
            cells = list(zip(p, u)) + list(zip(p[1:], u))
            assert len(set(cells)) == 2*r-1
            cycles[sum(1 << (i*r+j) for i, j in cells)] += 1
    subset_counts(matches, bits)
    subset_counts(cycles, bits)
    paths = factorial(r)**2
    assert cycles[-1] == paths
    size = (r-1)**2
    best = [0]*min(3, size)
    for retained, (m, count) in enumerate(zip(matches, cycles)):
        q = bits - retained.bit_count()
        # e < 11/4. Both checks use the stronger rational bound.
        assert m**(2*r)*11**q <= factorial(r)**(2*r)*4**q
        assert count <= m*factorial(r)
        for h in range(1, len(best)+1):
            num = count*comb(q, h)
            den = paths*comb(size, h)
            assert num*(11*size)**h <= den*(8*r*h)**h
            best[h-1] = max(best[h-1], num)
    ratios = [str(Fraction(x, paths*comb(size, i+1))) for i, x in enumerate(best)]
    print(f'paired r={r} restrictions={len(matches)} cycles={paths} max_drop={ratios}')


if __name__ == '__main__':
    for side in range(1, 4):
        clipped(side)
    for width in range(2, 5):
        paired(width)
