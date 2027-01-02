"""Rank, degree and sign checks on the signed triple coefficient spaces."""
from fractions import Fraction
from itertools import combinations, product
from math import comb

signs = (-1, 1)


def rank(rows):
    piv = {}
    for row in rows:
        v = list(map(Fraction, row))
        for j, u in piv.items():
            if v[j]:
                v = [x-v[j]*y for x, y in zip(v, u)]
        if any(v):
            j = next(i for i, x in enumerate(v) if x)
            piv[j] = [x/v[j] for x in v]
    return len(piv)


def pure(n):
    edges = list(combinations(range(n), 2))
    for e in combinations(range(n), 3):
        for s, t in product(signs, repeat=2):
            x = dict(zip(e, (1, s, t)))
            yield [1]+[x.get(i, 0)*x.get(j, 0) for i, j in edges]


def image(n, f, sigma, v):
    r = max(f)+1
    edge = {ij: i+1 for i, ij in enumerate(combinations(range(r), 2))}
    w = [v[0]]+[0]*len(edge)
    for (i, j), c in zip(combinations(range(n), 2), v[1:]):
        w[edge.get(tuple(sorted((f[i], f[j]))), 0)] += sigma[i]*sigma[j]*c
    return w


def ordinary(r):
    n = 2*r
    edges = list(combinations(range(n), 2))
    tight = []
    for e in combinations(range(n), 3):
        if any(i//2 == j//2 for i, j in combinations(e, 2)):
            tight.append([int(i in e and j in e) for i, j in edges])
    assert rank(tight) == len(edges)-comb(r, 2)-1
    return len(tight)


def check_signed(r, s):
    n = r*s
    f = [j//s for j in range(n)]
    sigma = [(-1)**j for j in range(n)]
    def proj(v):
        return image(n, f, sigma, v)
    tight = [v for v in pure(n) if not any(proj(v))]
    assert rank(tight) == comb(n, 2)-comb(r, 2)
    # Use one signed representative in each block for a linear section.
    reps = [s*i for i in range(r)]
    edges = list(combinations(range(n), 2))
    lifts = []
    for u in pure(r):
        v = [1]+[0]*len(edges)
        for (i, j), val in zip(combinations(reps, 2), u[1:]):
            v[1+edges.index((i, j))] = val*sigma[i]*sigma[j]
        assert proj(v) == u
        lifts.append(v)
    assert rank(tight+lifts) == comb(n, 2)+1
    # One factor on the quotient and d-1 on the kernel directions.
    # The example loses exactly one order at d=2 via (mass)*(linear).
    a = list(map(sum, zip(*tight)))
    assert not any(proj(a))
    tests = 0
    for d in range(1, 6):
        for v in lifts:
            early = (2*proj(v)[0]-proj(v)[1])**(d-1)
            for t in (Fraction(1, 2), Fraction(1, 10**30)):
                y = [x+t*w for x, w in zip(a, v)]
                val = y[0]*(2*proj(y)[0]-proj(y)[1])**(d-1)
                assert val == t**(d-1)*early*(a[0]+t) > 0
                tests += 1
    return len(tight), tests


def probability():
    tests = 0
    for n in range(3, 40):
        for s in range(2, 9):
            for j in range(1, n):
                assert comb(n*s, j*s) >= comb(n, j)*n**(s-1)
                tests += 1
            assert 2**(n*s-n) >= n**(s-1)
    return tests


if __name__ == "__main__":
    print("ordinary tight counts", [ordinary(i) for i in (3, 4, 5)])
    print("signed tight counts, polynomial checks",
          [check_signed(*p) for p in ((3, 2), (4, 2), (3, 3))])
    print("proper support bounds", probability())
