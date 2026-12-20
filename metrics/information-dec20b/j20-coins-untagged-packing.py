"""Two-site derivative, random image Gram and spectral escape controls."""
from fractions import Fraction as F
from itertools import product
from math import prod


def flags(n, delta):
    letters = (-1,0,1)
    sites = range(n)
    words = list(product(letters,repeat=n))
    nu = F(1,3)
    count = 0
    for x in product((-1,1),repeat=n):
        p = [{s:F(1,2) if s==0 else F(2+s*t,8) for s in letters} for t in x]
        u = delta/(1-delta)*max(sum((nu-row[y])**2/row[y] for y in letters) for row in p)
        assert u<=F(1,2)
        g = {y:F((sum((j+7)*x[j]*v for j,v in enumerate(y))**2+prod(1+v for v in y))%23-11,11)
             for y in words}
        a = {1:nu,0:-nu,-1:0}
        b = {-1:nu,0:-nu,1:0}
        C = max(sum(t[y]**2/row[y] for y in letters) for row in p for t in (a,b))
        def value(i,j,rows):
            return sum(g[y]*a[y[i]]*b[y[j]]*prod(rows[k][y[k]] for k in sites if k not in (i,j))
                       for y in words)
        raw = {(i,j):value(i,j,p) for i,j in product(sites,repeat=2) if i!=j}
        avg = dict.fromkeys(raw,0)
        error = 0
        for bits in product((0,1),repeat=n):
            weight = delta**sum(bits)*(1-delta)**(n-sum(bits))
            rows = [{s:nu if bits[i] else (p[i][s]-delta*nu)/(1-delta) for s in letters} for i in sites]
            for (i,j),v in raw.items():
                if bits[i] and bits[j]:
                    w = value(i,j,rows)
                    avg[i,j] += weight*w/delta**2
                    error += weight*(w-v)**2/delta**2
                    count += 1
        energy = sum(g[y]**2*prod(row[a] for row,a in zip(p,y)) for y in words)
        assert raw==avg and error <= 6*u*C*C*energy
    return count


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def packing(n):
    # n cyclic permutations are orthogonal as matrices. Their images need not be.
    good = bad = caps = 0
    for z in product((-1,1),repeat=n):
        images = [z[j:]+z[:j] for j in range(n)]
        if any(4*abs(dot(z,w))>n for w in images[1:]):
            bad += 1
            continue
        good += 1
        for p in (z,tuple(1 for _ in z),tuple((-1)**j for j in range(n))):
            chosen = [tuple(u if dot(p,w)>0 else -u for u in w)
                      for w in images if 4*abs(dot(p,w))>=3*n]
            m = len(chosen)
            total = [sum(a) for a in zip(*chosen)] if m else [0]*n
            assert 16*dot(total,total) <= 16*n*m+4*n*m*m
            assert (3*m*n)**2 <= 16*dot(p,p)*dot(total,total)
            assert m*9<=32
            caps += 1
    return good,bad,caps


def spectrum(k):
    # Equal halves of size k^4. A flat identity versus repeated
    # blocks of k^2 sites filled with 1/k. All row norms are one.
    m = k**4
    flat = {1:m}
    large = {k:k**2,0:m-k**2}
    for data in (flat,large):
        assert sum(data.values())==m
        assert sum(s*s*r for s,r in data.items())==m
        assert sum(s*r for s,r in data.items()) == (m if data==flat else m//k)
        for K in range(1,k+1):
            tail = sum(s*s*r for s,r in data.items() if s<=K)
            assert tail==(0 if data==large and K<k else m)
    return k*2


if __name__=='__main__':
    print('mixed flagged pairs',sum(flags(n,F(1,k)) for n in (2,3,4) for k in (7,19)))
    stats = [packing(n) for n in (4,8,12,16)]
    print('good, bad, caps',tuple(map(sum,zip(*stats))))
    assert stats == [(8,8,24),(0,256,0),(0,4096,0),(24320,41216,72960)]
    print('spectral cuts',sum(spectrum(k) for k in range(2,65)))
