"""Signed interactions and a reference-guided choice of minimizers."""
from itertools import product, permutations
from collections import Counter
from random import Random

rng = Random(413)
stats = Counter()
m = 7
choices = range(4)
top = -1


def rank(z):
    # Increasing loss, signed cross terms, and one cubic interaction.
    A = [int(v != top) for v in z]
    q = sum(5*a for a in A)
    for j in range(m):
        if A[j] and A[j-1]:
            q += 1 if z[j] == z[j-1] else -1
    return q+2*A[0]*A[1]*A[5]*(1 if z[5] == 1 else -1)


def extend(z, mask):
    return [v if mask >> j & 1 else top for j,v in enumerate(z)]


def check_spectral(y):
    vals = [rank(extend(y, t)) for t in range(1 << m)]
    for i in range(m):
        ds = [vals[t | 1 << i]-vals[t & ~(1 << i)] for t in range(1 << m)]
        assert min(ds) > 0
        a = ds.copy()
        for j in range(m):
            for t in range(1 << m):
                u = t ^ 1 << j
                if t < u:
                    a[t],a[u] = a[t]+a[u],a[t]-a[u]
        assert all(v == 0 or (t.bit_count() <= 2 and v % (1 << (m-2)) == 0)
                   for t,v in enumerate(a))
        assert sum(v*v for v in ds)*len(ds) <= 9**2*sum(ds)**2
        assert sum(v != 0 for v in a) <= 36**2*sum(ds)**2/len(ds)**2
        stats['marginal spectra'] += 1


def group(z, thin, i):
    rest = [j for j in thin if j != i]
    out = {}
    for c in choices:
        d = set()
        for sub in product([0,1], repeat=len(rest)):
            y = [top]*m
            for k,j in enumerate(rest):
                if sub[k]:
                    y[j] = z[j]
            base = rank(y)
            y[i] = c
            d.add(rank(y)-base)
            stats['responses'] += 1
        if len(d) == 1:
            out.setdefault(d.pop(), []).append(c)
    return out


def histories(z):
    thin = sorted(rng.sample(range(m), rng.randrange(2,6)))
    kept = {}
    for i in thin:
        for c,cell in group(z, thin, i).items():
            if len(cell) >= 2 and z[i] in cell:
                kept[i] = (c,cell)
    for perm in permutations(kept):
        y = [top]*m
        for i in perm:
            loss = rank(y)
            c,cell = kept[i]
            assert z[i] in cell
            for v in cell:
                y[i] = v
                assert rank(y) == loss+c
                stats['tied choices'] += 1
            y[i] = z[i]
        assert rank(y) == sum(c for c,_ in kept.values())
        stats['orders'] += 1


for _ in range(512):
    sample = rng.choices(choices,k=m)
    check_spectral(sample)
    histories(sample)
# Constant singleton responses on a reference history need not persist
# if the rest of the history is also moved off that reference.
def off(x,y):
    return int(x != top)+int(y != top)+int(x == y == 1)


for y in [top,0]:
    assert off(0,y) == off(1,y)
    assert off(y,0) == off(y,1)
assert off(0,1) < off(1,1)
print(dict(stats))
