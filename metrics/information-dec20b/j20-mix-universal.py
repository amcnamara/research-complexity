"""Exact finite checks for j20-mix-universal. Python 3.13, no dependencies."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def label(x, n, k):
    t = (n//k+1).bit_length()-1
    b = 2**t-1
    center = x
    for i in range(k):
        target = 0
        for j in range(b):
            if x >> (b*i+j) & 1:
                target ^= j+1
        if target:
            center ^= 1 << (b*i+target-1)
    return center


def partition(n, k):
    t = (n//k+1).bit_length()-1
    cells = {}
    for x in range(2**n):
        c = label(x, n, k)
        cells.setdefault(c, []).append(x)
    assert len(cells) == 2**(n-t*k)
    assert all(len(row) == 2**(t*k) for row in cells.values())
    return cells


def low_degree(f, n, k):
    # Multilinear Mobius inversion on the full bit cube.
    a = list(f)
    for i in range(n):
        for x in range(2**n):
            if x >> i & 1:
                a[x] -= a[x ^ (1 << i)]
    assert all(not c or x.bit_count() <= k for x, c in enumerate(a))


def tables(n, k):
    t = (n//k+1).bit_length()-1
    b = 2**t-1
    cells = partition(n,k)
    def blocks(x):
        return [(x >> (i*b)) & ((1 << b)-1) for i in range(k)]
    def penalty(x):
        return (x >> (k*b)).bit_count() + sum(z.bit_count()*(z.bit_count()-1)
                                               for z in blocks(x))
    def entry(x,y):
        return prod(1-z.bit_count() if j == 0 else int(bool(z & j))
                    for z,j in zip(blocks(x), blocks(y)))
    for c, row in cells.items():
        g = [penalty(x ^ c) for x in range(2**n)]
        low_degree(g, n, k)
        assert all((g[x] == 0) == (x in row) for x in range(2**n))
        cols = {}
        for y in row:
            f = [entry(x ^ c, y ^ c) for x in range(2**n)]
            low_degree(f,n,k)
            assert all(f[x] == (x==y) for x in row)
            cols[y] = f
        assert max(sum(abs(f[x]) for f in cols.values())
                   for x in range(2**n)) <= (2*b-1)**k
        yield row, g, cols


def rational_repair():
    # An exact first step on a skew positive table. Powers of two avoid
    # any floating approximation of exponentials or logarithms.
    n, k = 6, 2
    cells = list(tables(n,k))
    weights = [2**((x*x+7*x)%13) for x in range(2**n)]
    p = [F(u, sum(weights)) for u in weights]
    B, M = 25, len(cells)
    penalty = 1
    while 2**penalty < (2/min(p))**B*(8*B*M/min(p)):
        penalty += 1
    def leak(q):
        out = [F(0)]*len(q)
        for row, g, cols in cells:
            for x in range(len(q)):
                if g[x]:
                    w = prod(q[y]**cols[y][x] for y in row)*F(1,2)**(penalty*g[x])
                    assert 0 < w <= min(p)/(8*B*M)
                    out[x] += w
        return out
    # Two points in the box including its lower endpoints.
    q = [v if i % 2 else v/2 for i,v in enumerate(p)]
    u,v = leak(p), leak(q)
    assert all(px/2 <= px-e <= px for px,e in zip(p,u))
    assert 4*max(abs(x-y) for x,y in zip(u,v)) <= max(abs(x-y) for x,y in zip(p,q))
    return len(p)*2*(M-1)


def overlaps(n,k):
    # Use all centers and two shells. Disjointize, then certify exact
    # exposure even when most original points had to be removed.
    taken = set()
    cuts = 0
    for c,j in product(range(2**n),[k,k-1]):
        members = [x for x in range(2**n) if (x ^ c).bit_count()==j]
        fresh = set(members)-taken
        deleted = [x ^ c for x in members if x in taken]
        if not fresh:
            continue
        cuts += bool(deleted)
        vals = [((x^c).bit_count()-j)**2+sum((m & (x^c))==m for m in deleted)
                for x in range(2**n)]
        assert all((a==0)==(x in fresh) for x,a in enumerate(vals))
        low_degree(vals,n,k)
        taken |= fresh
    assert len(taken)==2**n
    return cuts


if __name__ == "__main__":
    cubes = words = entries = 0
    for n in range(2,15):
        for k in range(2,min(n,5)+1):
            cells = partition(n,k)
            assert len(cells)*sum(comb(n,j) for j in range(k+1)) >= 2**n
            cubes += 1
            words += 2**n
    for n,k in ((6,2),(7,2),(9,3),(8,4)):
        entries += sum(len(c)*2**n for c,_,_ in tables(n,k))
    print("partitions, words, interpolation entries", cubes, words, entries)
    print("nonempty cut shells", sum(overlaps(7,k) for k in (2,3,4)))
    print("exact outside contributions",rational_repair())
