"""Boundary checks on r=3, k=9. Suppress unused bits of the n=36 display."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd


labels = range(9)
pairs = list(combinations(labels, 2))
masks = list(combinations(labels, 3))
words = [(s, t, frozenset(v)) for s, t in product(range(2), repeat=2)
         for size in range(10) for v in combinations(labels, size)]
d = len(pairs)


def loss(a, x):
    s, t, v = x
    u = len(v.intersection(a))
    return t - s*t + (s-t)*u + u*(u-1)//2


def pair_row(a):
    return [int(i in a and j in a) for i, j in pairs]


def small_region():
    # The segment endpoint reads eps minus the number of labels outside base.
    base = (0, 1, 2)
    block_a = [(a, (0, 1, frozenset(a))) for a in masks if 0 in a and a != base]
    block_b = [(tuple(sorted((3, i, j))), (0, 0, frozenset((i, j))))
               for i, j in combinations([1, 2, 4, 5, 6, 7, 8], 2) if (i, j) != (1, 2)]
    marks = block_a+block_b
    assert len(set(a for a, _ in marks)) == len(marks) == 47 > d
    assert all(loss(base, x) == 0 and loss(a, x) == 1 for a, x in marks)
    for (a, x), (b, y) in combinations(marks, 2):
        assert loss(a, y)*loss(b, x) == 0
    for eps in [F(1, 2), F(1, 10**40), F(1, 2**512)]:
        t = eps/3
        assert all(eps - t*len(set(a)-set(base)) >= 0 for a in masks)
        assert all((1-t)*loss(base, x)+t*loss(a, x) == t for a, x in marks)
    print("small region marks, incompatible pairs", len(marks), len(marks)*(len(marks)-1)//2)


def alternating(p):
    # All eight triples use one member from each of three disjoint pairs.
    return {tuple(sorted(p[i][bit] for i, bit in enumerate(bits))):
            (-1)**sum(bits) for bits in product(range(2), repeat=3)}


def basis_with_trades():
    trades = [alternating(p) for p in (
        ((0, 1), (2, 3), (4, 5)), ((0, 2), (1, 3), (6, 7)))]
    omitted = [next(iter(t)) for t in trades]
    starter = [a for t in trades for a in t if a not in omitted]
    # Verify the 14 given rows are independent, then complete that list.
    basis, pivots = [], {}
    for a in starter + masks:
        v = pair_row(a)
        for i, u in sorted(pivots.items()):
            if v[i]:
                v = [u[i]*x - v[i]*y for x, y in zip(v, u, strict=True)]
        if any(v):
            divisor = gcd(*v)
            pivots[next(i for i, x in enumerate(v) if x)] = [x//divisor for x in v]
            basis.append(a)
    assert len(basis) == d == 36 and basis[:14] == starter
    assert all(a not in basis for a in omitted)
    coeff = [[-t.get(a, 0) for a in basis] for t in trades]
    for a, c in zip(omitted, coeff, strict=True):
        assert sum(c) == 1 and c.count(-1) == 3 and c.count(1) == 4
        assert [sum(c[i]*pair_row(b)[j] for i, b in enumerate(basis))
                for j in range(d)] == pair_row(a)
    assert all(x*y == 0 for x, y in zip(*coeff, strict=True))
    return basis, omitted, coeff


def walls():
    basis, omitted, (c, e) = basis_with_trades()
    columns = [[loss(a, x) for a in basis] for x in words]
    M = max(map(sum, columns))
    assert all(0 <= loss(a, x) <= 6 for a in masks for x in words)
    assert all([loss(a, (0, 0, frozenset(p))) for p in pairs] == pair_row(a)
               for a in masks)
    assert all(0 <= M-sum(col) for col in columns)
    # Two groups of three wall constraints are tight at the base mixture.
    free = [i for i in range(d) if c[i] != -1 and e[i] != -1]
    anchor = [F(int(i in free), len(free)) for i in range(d)]
    assert len(free) == d-6 and sum(anchor) == 1
    first, second = c.index(-1), e.index(-1)
    base_values = [sum(y*z for y, z in zip(anchor, col, strict=True)) for col in columns]
    crossed = tests = failures_before_scaling = 0
    for flat in [F(1, 7), F(1, 10**45)]:
        # In the polytope conv(0,q_i), the reading of q_i is -rho_i*h_i.
        # h is the coordinate vector in the 36-row basis of pair readings.
        rho = [flat if x == -1 else flat**2 for x in c]
        gamma = 2*M/min(rho)
        for u, v in [(0, 0), (F(1, 4), 0), (0, F(1, 4)), (1, 0), (0, 1),
                     (flat, flat**2), (flat**2, flat), (flat**3, flat**5)]:
            assert min(u, v, 1-u-v) >= 0
            h = [(1-u-v)*a+u*b+v*z for a, b, z in zip(anchor, c, e, strict=True)]
            q = [-x*y for x, y in zip(rho, h, strict=True)]
            top = max(0, *q)
            assert top == max(flat*u, flat**2*v)
            expected = [(1-u-v)*w+u*loss(omitted[0], x)+v*loss(omitted[1], x)
                        for w, x in zip(base_values, words, strict=True)]
            for point in [F(0), (q[first]+q[second])/4]:
                gap = top-point
                assert 2*gap >= top
                shift = gamma*gap
                assert min(h)+shift/M >= 0
                failures_before_scaling += int(min(h)+F(gap, M) < 0)
                # Clear denominators once to check every translated entry.
                den = (shift/M).denominator
                for r in h:
                    den *= r.denominator//gcd(den, r.denominator)
                alpha = [int(den*(z+shift/M)) for z in h]
                residual = int(den*shift/M)
                for col, w in zip(columns, expected, strict=True):
                    actual = sum(i*j for i, j in zip(alpha, col, strict=True))
                    actual += residual*(M-sum(col))
                    assert actual == den*(w+shift)
                    tests += 1
                crossed += 1
    assert failures_before_scaling
    print("rank, words, point-row pairs, translated entries, unscaled sign failures",
          d, len(words), crossed, tests, failures_before_scaling)


if __name__ == "__main__":
    small_region()
    walls()
