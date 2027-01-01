"""Finite arithmetic for slice-records.md. The tests use only designated contacts."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, gcd, prod


def selectors(m):
    # Two blocks, two payload positions and two counter bits each.
    ell, b, d = 2, 2, 2
    n = b*ell
    K = n + m + 2*b*d + 2
    template = tuple(int(i < (m+1)//2) for i in range(m))
    ranks = [[(1, 2) if (i+j) % 2 == 0 else (2, 1) for j in range(b)]
             for i in range(m)]
    actual, predicted = set(), set()
    # Independent enumeration of the claimed zero sets.
    for i in range(-1, m):
        sel = tuple(v ^ (h == i) for h, v in enumerate(template))
        for payload in product((0, 1), repeat=n):
            counts = [sum(payload[2*j:2*j+2]) for j in range(b)]
            if i >= 0 and any(payload[2*j+a] != (ranks[i][j][a] <= counts[j])
                              for j in range(b) for a in range(ell)):
                continue
            u = tuple(((counts[j] if i >= 0 else 0) >> bit) & 1
                      for j in range(b) for bit in range(d))
            for fill in product((0, 1), repeat=2):
                if sum(sel)+sum(fill) == sum(template)+1:
                    predicted.add(payload+u+tuple(1-x for x in u)+sel+fill)
    for x in product((0, 1), repeat=K):
        a, c = x[4:8], x[8:12]
        sel, fill = x[12:12+m], x[-2:]
        z = [i for i in range(m) if sel[i] != template[i]]
        J = len(z)
        gap = sum((p+q-1)**2 for p, q in zip(a, c))
        gap += (sum(sel)+sum(fill)-sum(template)-1)**2
        for j, A in enumerate((1, 11)):
            u = a[2*j]+2*a[2*j+1]
            s = sum(x[2*j:2*j+2])
            cost = sum((2*ranks[i][j][a0]-1)*x[2*j+a0]
                       for i in z for a0 in range(ell))
            gap += A*(u*u-2*u*s+2*ell*(1-J)*u+cost+8*ell**2*comb(J, 2))
        assert gap >= 0
        if gap == 0:
            actual.add(x)
    assert predicted == actual
    tight = {x for x in actual if sum(x) == (K+1)//2}
    assert {x[:4] for x in tight} == {x for x in product((0, 1), repeat=n)
                                       if sum(x) == 2}
    print('position count', K, 'assignments', 2**K, 'zero gaps', len(actual),
          'balanced', len(tight))


def layer(k):
    h = (k+1)//2
    rows = [sum(1 << i for i in v) for v in combinations(range(k), h)]
    hits = 0
    for j in range(1, k-h+1):
        def chi(x):
            return prod(((x >> (2*i)) & 1) - ((x >> (2*i+1)) & 1)
                        for i in range(j))
        values = list(map(chi, rows))
        anchor = rows[values.index(1)]
        def sums(x):
            out = Counter()
            for y, val in zip(rows, values):
                out[(x & y).bit_count()] += val
            return out
        base = sums(anchor)
        for x, val in zip(rows, values):
            expr = sums(x)
            for l in base:
                assert expr[l] == val*base[l]
                hits += 1
    return hits


def triples():
    # Check the cumulative-pair test and reconstruction away from exceptions.
    a = 4
    population = list(permutations(range(1, a+1)))
    count = dispersed = line_checks = 0
    for x, y, z in product(population, repeat=3):
        order = sorted(range(a), key=x.__getitem__)
        pairs = [(sum(y[j]-x[j] for j in order[:h]),
                  sum(z[j]-x[j] for j in order[:h])) for h in range(a+1)]
        assert all(u >= 0 and v >= 0 for u, v in pairs)
        directions = {(u//gcd(u, v), v//gcd(u, v)) for u, v in pairs if u or v}
        for u, v in directions:
            off = {h for h, (c, d) in enumerate(pairs) if c*v != d*u}
            bad = [h for h, j in enumerate(order, 1)
                   if (y[j]-x[j])*v != (z[j]-x[j])*u]
            assert all(h in off or h-1 in off for h in bad)
            assert len(bad) <= 2*len(off)
            line_checks += 1
        dispersed += len(directions) >= 2
        count += 1
    assert dispersed == 24*23*22
    print('triples', count, 'two directions', dispersed, 'line tests', line_checks)


def weighted():
    # A finite tree of uniform injections of a smaller balanced family.
    # The conditional mean of final survivor mass is the present density.
    # Use two frozen templates, each with a fixed one and zero.
    def next_layer(rows, d):
        return [{x >> 1 for x in rows if x & 1 and not (x >> (d-1))},
                {x >> 1 for x in rows if not x & 1 and x >> (d-1)}]
    def shift(rows, d, perm):
        return {sum(((x >> j) & 1) << i for i, j in enumerate(perm)) for x in rows}
    def subfamilies(rows, d):
        # All ordered choices of which two positions to freeze, with
        # both templates. Every remaining label is equally likely.
        for i, j in permutations(range(d), 2):
            order = [i]+[a for a in range(d) if a not in (i, j)]+[j]
            yield from next_layer(shift(rows, d, order), d)
    rows = {x for x in range(1 << 6) if x.bit_count() == 3 and x % 3 == 1}
    vals = []
    for group in subfamilies(rows, 6):
        sample = [F(len(s), 2) for s in subfamilies(group, 4)]
        assert sum(sample)/len(sample) == F(len(group), 6)
        vals.extend(sample)
    assert sum(vals)/len(vals) == F(len(rows), 20)
    print('terminal paths', len(vals), 'mean', sum(vals)/len(vals))


if __name__ == '__main__':
    selectors(1)
    selectors(2)
    triples()
    print('slice character equations', sum(layer(k) for k in range(4, 11)))
    weighted()
