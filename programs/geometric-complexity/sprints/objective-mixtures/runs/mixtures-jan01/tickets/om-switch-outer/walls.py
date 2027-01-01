"""Exact checks on the tight backgrounds and subsequent residuals in walls.md."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def sets(xs):
    return [frozenset(t) for n in range(len(xs)+1) for t in combinations(xs, n)]


def layout(m):
    r = 2*m
    groups = [frozenset((2*i, 2*i+1)) for i in range(3*m)]
    fillers = sorted(frozenset().union(*groups[2*m:]))
    words = [frozenset().union(*(groups[2*i+(i not in w)] for i in range(m)))
             for w in sets(range(m))]
    opposite = [(a, b) for i in range(m) for a in groups[2*i] for b in groups[2*i+1]]
    return r, groups, fillers, words, opposite


def exchanges(m):
    r, groups, f, words, opp = layout(m)
    labels = frozenset(range(3*r))
    tight = set()
    for x, y in opp:
        for z in labels-{x, y}:
            for padding in combinations([i for i in f if i != z], r-3):
                tight.add(frozenset((x, y, z, *padding)))
    assert all(len(a & w) in (1, 2) for a in tight for w in words)
    swaps = 0
    # For each pair in a part, the r-1 element remainders admit
    # enough singleton exchanges to equate every coefficient difference.
    for block in [*groups[:2*m], frozenset(f)]:
        for i, j in combinations(sorted(block), 2):
            remainders = {a-{i} for a in tight if i in a and j not in a
                          and ((a-{i}) | {j}) in tight}
            left = labels - {i, j}
            assert remainders
            seen = {min(left)}
            while True:
                more = {b for a in remainders for x in seen & a for b in left-a
                        if (a-{x}) | {b} in remainders}
                if more <= seen:
                    break
                seen.update(more)
            assert seen == left
            swaps += 1
    return len(tight), swaps


def prices(m):
    r, groups, f, words, opp = layout(m)
    edges = list(combinations(range(3*r), 2))
    def pairs(a):
        return [int(i in a and j in a) for i, j in edges]
    def value(w, y):
        return sum((2-r*((i in w)+(j in w))+r*(r-1)*(i in w)*(j in w))*t
                   for (i, j), t in zip(edges, y))
    base = [pairs({x, y, *f[:r-2]}) for x, y in opp]
    N = len(base)
    v = list(map(sum, zip(*base)))
    assert max(v) == N and all(value(w, v) == 0 for w in words)
    C = 32*len(edges)*(12*r+2)**2 + 2
    delta = F(1, 2*N*C)
    count = 0
    for I in sets(range(m)):
        mask = {*(4*i for i in I), *f[:r-len(I)]}
        x = pairs(mask)
        w = [(1-delta)*F(a, N)+delta*b for a, b in zip(v, x)]
        assert max(w) == 1
        # First multiplier N, unit first scale, fixed first vector v.
        res = [N*u-a for u, a in zip(w, v)]
        A = max(map(abs, res))
        t = [N*b-a for a, b in zip(v, x)]
        q = max(map(abs, t))
        assert 0 < C*A <= 1 and A <= N*delta and q >= 1
        assert all(q*z == A*i for z, i in zip(res, t))
        for X, W in zip(sets(range(m)), words):
            j = len(I & X)
            assert len(mask & W) == j
            g = 1 - j + comb(j, 2)
            assert value(W, t) == N*r*(r-1)*g
            assert value(W, w) == delta*r*(r-1)*g
            count += 1
    return count


def counts():
    cases = 0
    for a, blocks in product(range(2, 9), range(2, 51)):
        for j in range(1, blocks):
            assert comb(a*blocks, a*j) >= comb(blocks, j)**a
            assert comb(blocks, j) >= blocks
            cases += 1
    return cases


if __name__ == "__main__":
    for n in (2, 3, 4):
        print("bits", n, "tight masks, exchange pairs", exchanges(n),
              "spike entries", prices(n))
    print("count inequalities", counts())
