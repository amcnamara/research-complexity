"""Small direct mixture controls for the two extensions in cone.md."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def subsets(pool):
    for h in range(len(pool)+1):
        yield from map(frozenset, combinations(sorted(pool), h))


def loss(j):
    return 1-j+comb(j, 2)


def rare(r):
    labels = set(range(3*r))
    D = set(range(r+2))
    L = labels-D
    pairs = list(combinations(sorted(labels), 2))
    masks = [A for A in map(set, combinations(sorted(labels), r)) if len(A & L) <= 2]
    probs = [1 + sum(i*i for i in A) for A in masks]
    def total(predicate):
        return sum(v for A, v in zip(masks, probs) if predicate(A))
    p = {i: total(lambda A: i in A) for i in labels}
    w = {(i, j): total(lambda A: i in A and j in A) for i, j in pairs}
    def cross(i, j):
        return w[tuple(sorted((i, j)))]
    tests = 0
    for U in subsets(D):
        f = sum(v*loss(len(A & U)) for A, v in zip(masks, probs))
        mass = {S: total(lambda A: not U & A and S == A & L)
                for S in subsets(L) if len(S) <= 2}
        assert sum(mass.values()) <= f
        cost = {i: p[i]-sum(cross(i, j) for j in U) for i in L}
        for i in L:
            assert cost[i] <= sum(v for S, v in mass.items() if i in S)
        for i, j in combinations(sorted(L), 2):
            assert sum(v for S, v in mass.items() if {i, j} <= S) <= cross(i, j)
        for W in subsets(L):
            F0 = f-sum(cost[i] for i in W)+sum(cross(i, j) for i, j in combinations(W, 2))
            assert F0 == sum(v*loss(len(A & (U | W))) for A, v in zip(masks, probs))
            assert F0 >= sum(v*loss(len(S & W)) for S, v in mass.items()) >= 0
            tests += 1
    # A fixed support of 4 has pair mass at least singleton mass on
    # all subsets of size at least 9 for the uniform r=4, k=12 law.
    for t in range(3, 3*r+1):
        for u in range(t, 3*r+1):
            assert comb(u-2, t-2)*(u-1) == comb(u-1, t-1)*(t-1)
            if r == 4 and t >= 9:
                assert comb(u, 2)*r*(r-1) >= u*r*(3*r-1)
    print(r, len(masks), 'masks,', tests, 'mixed word bounds')


def centers(r):
    # Uniform layers. Record the possible zeros in the three cases.
    labels = set(range(3*r))
    hist = [0, 0, 0]
    tests = 0
    for kind, sizes, hits in ((0, range(2, 2*r+1), (1, 2)),
                               (1, [2], (0, 1)),
                               (2, range(1, 2*r-1), (0,))):
        for m in sizes:
            V = set(range(m))
            cases = [set(A) for A in combinations(labels, r) if len(V.intersection(A)) in hits]
            for W in subsets(labels):
                tight = all(loss(len(W & A)) == 0 for A in cases)
                if tight:
                    assert kind == 0 and (W == V or r == 3 and W == labels-V)
                    assert all(W & P in (P, set()) for P in (V, labels-V))
                    hist[kind] += 1
                tests += 1
    print(r, tests, 'center word checks, zero counts', hist)


def scales():
    # Near-signed prefix fixture with disappearing scales and earlier
    # integer vector carrying all mass in its own mask.
    for z in [10, 10**6, 10**50]:
        a = (1, 1, 0)
        b = (1, 0, 1)
        v = (a, tuple(y-x for x, y in zip(a, b)), tuple(1-y for y in b))
        w = tuple(z*z*x+z*y+1 for x, y in zip(a, b))
        s = (z*z+z+1, z+1, 1)
        for i in range(3):
            vals = [F(w[j], s[i])-v[i][j]-
                    sum(F(s[h]*v[h][j], s[i]) for h in range(i)) for j in range(3)]
            assert max(map(abs, vals)) <= F(2, z)
    # t=s+1 light labels per mask in a label-tilted uniform layer.
    for r, J, s in product((4096, 20000), (3, 12), (0, 1, 7)):
        d = comb(3*r, 2)
        C = 32*d*(12*r+2)**2+2
        t, N = s+1, 2*r+s+1
        upper = F(2*t, N)
        assert upper + F(4, C) < (1-F(12, C))/(2*J)
        assert t-(s+2)*upper-3*r*F(8, C) > s*(1+F(24, C))
        assert F(2*(N-t), N*(N-1)*(N+1)) > F(2, C)
    print('9 prefix scales, 12 rare-layer obstructions')


if __name__ == '__main__':
    for r in (3, 4):
        rare(r)
        centers(r)
    scales()
