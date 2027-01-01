"""Exact mask, rank and proper-subset controls for the sign-list reduction."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd


def extend(pivots, row):
    for j, b in pivots:
        if row[j]:
            row = tuple(b[j]*x-row[j]*y for x, y in zip(row, b))
    if not any(row):
        return pivots
    j = next(i for i, x in enumerate(row) if x)
    g = gcd(*row)
    return pivots + [(j, tuple(x//g for x in row))]


def rank(rows):
    pivots = []
    for row in rows:
        pivots = extend(pivots, row)
    return len(pivots)


def combination(rows, weights):
    return tuple(sum(w*r[i] for r, w in zip(rows, weights)) for i in range(len(rows[0])))


def run():
    # One width-four sign block in a single output. The tag count is
    # deliberately enlarged to test the rounding proof at this small width.
    d, b, M = 4, 2, 16384
    rows = [(1,)+a for a in product((1, -1), repeat=d-1)]
    n = len(rows)
    assert M >= 64*b*n*n
    bases = [a for a in combinations(range(n), d) if rank([rows[i] for i in a]) == d]
    x = [Q(sum(i in a for a in bases), len(bases)) for i in range(n)]
    assert x == [Q(2*b, n)]*n
    coeffs = [257**i for i in range(n)]
    extra = combination(rows, coeffs)
    lifted = rows + [tuple(a+c for a, c in zip(row, extra)) for row in rows] + [extra]
    assert all(rank(pair) == 2 for pair in combinations(lifted, 2))
    # Tag zero is reserved, tag one carries the extra row. Each mask
    # has a private tag. Prefixes of one shared pool provide the rest.
    p = Q(1, n)
    pp = p+(1-p)/M
    k = [int(M*(xi/b-pp)/(2-p)) for xi in x]
    assert min(k) > 2*n and n+max(k)+2 <= M
    groups = Counter()
    for tag in range(M):
        active = tuple(i for i in range(n) if tag == 2+i or n+2 <= tag < n+1+k[i])
        groups[(tag == 1, active)] += 1
    assert all(groups[(False, (i,))] for i in range(n))
    assert groups[(False, ())] and groups[(True, ())]
    costs = [0]*len(lifted)
    dense_hits = 0
    for word in product((1, -1), repeat=d):
        pattern = tuple(word[0]*a for a in word)
        vals = [word[0]*int(a == pattern) for a in rows]
        assert combination(rows, vals) == word
        # A dense invertible change destroys the small marginal premise.
        mixed = [n*t-2*sum(vals) for t in vals]
        assert [n*t-2*sum(mixed) for t in mixed] == [n*n*t for t in vals]
        dense_hits += sum(map(bool, mixed))
        for (g, active), count in groups.items():
            masks = [int(i in active) for i in range(n)]
            columns = ([(v, -c*int(g), -m) for v, c, m in zip(vals, coeffs, masks)]
                       + [(0, 0, m) for m in masks] + [(0, int(g), -sum(masks))])
            for j, target in enumerate([word, (0,)*d, (0,)*d]):
                assert combination(lifted, [r[j] for r in columns]) == target
            for i, val in enumerate(columns):
                costs[i] += count*int(any(val))
    assert dense_hits == n*2**d
    unit = 2**d*M
    assert all(Q(costs[i]+costs[n+i], unit) == pp+(2-p)*k[i]/M for i in range(n))
    assert 2*n < Q(costs[-1]*M, unit) < Q(M, b)
    W = sum(costs)
    assert d*unit < b*W < (d+1)*unit
    oldr = [rank([r for i, r in enumerate(rows) if mask >> i & 1]) for mask in range(2**n)]
    examined, ties, least = 0, 0, W*d

    def walk(i, pivots, pairs, weight, extra_in):
        nonlocal examined, ties, least
        if i == len(lifted):
            examined += 1
            r = len(pivots)
            assert r >= min(d, oldr[pairs]+extra_in)
            gap = r*W-d*weight
            assert gap >= 0
            if 0 < weight < W:
                assert gap > 0
                least = min(least, gap)
            ties += gap == 0
            return
        walk(i+1, pivots, pairs, weight, extra_in)
        more = pivots if len(pivots) == d else extend(pivots, lifted[i])
        walk(i+1, more, pairs if i == 2*n else pairs | (1 << (i % n)),
             weight+costs[i], i == 2*n)

    walk(0, [], 0, 0, False)
    assert ties == 2 and examined == 2**len(lifted)
    print('bases, tag patterns, subsets, ties', len(bases), len(groups), examined, ties)
    print('total activity, least strict rank-cost gap', Q(W, unit), Q(least, unit))
    # If the extra direction is the negative of the first row, its
    # shifted copy has rank zero despite the positive mask cost.
    bad = tuple(a-a for a in rows[0])
    assert rank([bad])*W-d*costs[n] < 0
    # Without shared tags, disjoint masks would already exceed the
    # extra-row cap even if their union fit inside the tag set.
    assert b*(sum(k)+1) > M
    print('dense hits, rank failure, disjoint mask count', dense_hits, rank([bad]), sum(k)+1)




def completion():
    # Check the quotient argument on a six-dimensional coefficient space.
    # The first four rows restricted to the kernel form a simplex.
    # Activities in this control are abstract integer weights.
    unit = [tuple(int(i == j) for i in range(3)) for j in range(3)]
    simple = unit + [(1, 1, 1)]
    costs = [4]*4 + [8]*3 + [1, 8]
    weak = [4]*4 + [1]*5
    rows = [a + (i+1, 2-i, i**2) for i, a in enumerate(simple)]
    rows += [(0, 0, 0) + a for a in simple+[(1, 2, 3)]]
    assert rank(rows) == 6 and all(rank(pair) == 2 for pair in combinations(rows, 2))
    best, worst, bad = Q(0), [], 0
    for bits in range(1, 1 << len(rows)):
        selected = [i for i in range(len(rows)) if bits >> i & 1]
        d = 6-rank([r for i, r in enumerate(rows) if i not in selected])
        kernel = 3-rank([r[:3] for i, r in enumerate(rows[:4]) if i not in selected])
        assert d <= kernel + sum(i in selected for i in (4, 5, 6))
        val = Q(d, sum(costs[i] for i in selected))
        if val > best:
            best, worst = val, [bits]
        elif val == best:
            worst.append(bits)
        bad += Q(d, sum(weak[i] for i in selected)) > Q(3, 16)
    assert best == Q(3, 16) and worst == [15] and bad
    print('completion subsets, maximizers, violations at weak prices', 511, len(worst), bad)


if __name__ == '__main__':
    run()
    completion()
