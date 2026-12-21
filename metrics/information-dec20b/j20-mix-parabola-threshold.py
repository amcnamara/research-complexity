"""Exact integer tests for quantile chords, shared coordinates and disjoint ranks."""
from bisect import bisect_right
from math import isqrt
from random import Random

def sums(a):
    out = [0]
    for t in a:
        out.extend([v+t for v in out])
    return out

def best(a, width2):
    a = sorted(a)
    j, k = 0, 1
    for i, x in enumerate(a):
        while (x-a[j])**2 > width2:
            j += 1
        k = max(k, i-j+1)
    return k

def test(a, b, c, e):
    # eta = 1/32. Bijection of sign and bit cubes.
    x = [z+c for z in sums(a)]
    y = [z+e for z in sums(b)]
    f = [v-u*u for u,v in zip(x,y)]
    g = sorted(z for z in f if z >= 0)
    if not g:
        return (0,)*6
    r2 = g[(len(g)-1)//32]
    total = len(x)
    h = sum(0 <= v <= r2 for v in f)
    assert 8*best(x,16*r2)*total**7 >= h**8
    # For every prefix test the two-event union bound.
    for i in range(len(a)+1):
        l, u = sums(a[:i]), sums(a[i:])
        assert h**4 <= total**3*(best(l,4*r2)*len(u)+best(u,4*r2)*len(l))
    # Greedy disjoint intervals of attainable X. Midpoint avoids radicals.
    xs = sorted(set(x))
    intervals = []
    while xs:
        hi = bisect_right(xs, xs[0]+isqrt(4*r2))
        intervals.append((xs[0],xs[hi-1]))
        xs = xs[hi:]
    p = {}
    for l,u in intervals:
        for z in set(x):
            if l <= z <= u:
                assert z not in p
                p[z] = l+u
    accept = [4*v >= 4*z*p[z]-p[z]**2+4*r2 for z,v in zip(x,y)]
    assert all((v < r2 or ok) and (not ok or v >= 0) for v,ok in zip(f,accept))
    assert 32*sum(accept) >= 31*len(g)
    s = {0}
    for v in a:
        if all((z+v-t)**2 > 16*r2 for z in s for t in s):
            s |= {z+v for z in s}
    assert len(s)*best(x,16*r2) <= total
    return (1,int(r2 == 0),len(a)+1,total,len(g)-sum(accept),len(intervals))

def ranks(a, b):
    u = sorted(z*z for z in sums(a))
    v = sorted(sums(b))
    n = retained = cells = k = 0
    for y in v:
        j = bisect_right(u,y)
        if 8*j > 9*k:
            k = j
            cells += 1
        assert k <= j and 8*j <= 9*k
        n += j
        retained += k
    assert 8*(n-retained) <= n
    return cells

if __name__ == "__main__":
    rng = Random(20261221)
    trials = []
    for i in range(500):
        n = 5+i%6
        a = [rng.randrange(-15,16) for _ in range(n)]
        b = [rng.randrange(-50,51) for _ in range(n)]
        trials.append(test(a,b,rng.randrange(-20,21),rng.randrange(-25,51)))
    for i in range(2,11):
        a = [1<<j for j in range(i)]
        trials.extend([test(a,a,0,0),test(a,a,0,1<<i),test(a,a,0,1<<(2*i))])
    print("nonempty, zero radii, prefix splits, words, lost, cells",
          *map(sum,zip(*trials)))
    print("rank buckets",sum(ranks([rng.randrange(-10,11) for _ in range(9)],
                                  [rng.randrange(-50,51) for _ in range(10)])
                              for _ in range(256)))
