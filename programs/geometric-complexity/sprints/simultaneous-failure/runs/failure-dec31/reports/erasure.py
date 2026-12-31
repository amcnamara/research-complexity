"""Exact finite checks of the selector error test and normal perturbations."""
from itertools import product
from math import comb


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(row)
        for j in sorted(pivots):
            if v[j]:
                w = pivots[j]
                v = [w[j]*a-v[j]*b for a, b in zip(v,w)]
        if any(v):
            pivots[next(j for j, a in enumerate(v) if a)] = v
    return len(pivots)


count = 0
for p, k in [(1, 2), (2, 2), (3, 2), (4, 1)]:
    masks = list(product(range(2), repeat=p))
    for data in product((-1, 0, 1), repeat=(p+1)*k):
        columns = [data[i:i+p] for i in range(0, p*k, p)]
        v = data[p*k:]
        good = [x for x in masks if all(sum(a*b for a,b in zip(x,c)) == t
                                       for c,t in zip(columns,v))]
        d = rank(columns)
        assert len(good)*2**d <= 2**p
        if len(good)*2 > 2**p:
            assert d == 0 and all(b == 0 for b in v)
        count += 1
for p in range(1, 65):
    assert comb(64*p,p)*3**(63*p)*2**(5*p) <= 2**(118*p)
for r in range(1, 6):
    for values in product((-1,0,1), repeat=r):
        if not any(values):
            continue
        evals = [sum(a*j**i for i,a in enumerate(values)) for j in range(1,2*r+1)]
        assert sum(y != 0 for y in evals) >= r+1
        for d in range(-3,4):
            assert sum(d+s*y != 0 for s in (-1,1) for y in evals) >= r+1
print(count, "affine systems, 64 probability bounds, perturbations through dimension 5")
