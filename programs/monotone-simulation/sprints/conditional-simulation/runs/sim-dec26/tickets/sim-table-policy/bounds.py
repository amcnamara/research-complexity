"""Finite checks of forest extraction and of the log-gap comparison inequalities."""
from fractions import Fraction as F
from itertools import combinations
from math import comb,isqrt
from random import Random

def thin(prices, M):
    L = len(prices)
    h = isqrt(M)//(10*L)
    assert h
    centers = {}
    for j,S in enumerate(prices):
        d = {}
        for a,b in S:
            d[a] = d.get(a,0)+1
            d[b] = d.get(b,0)+1
        v = max(d,key=d.get)
        if d[v]**2>=M:
            centers[j] = v
    used = set(centers.values())
    selected = {}
    for j,c in centers.items():
        S = [(a,b) for a,b in prices[j] if c in (a,b) and a+b-c not in used]
        selected[j] = S[:h]
        used.update(a+b-c for a,b in selected[j])
    for j in range(L):
        if j in centers:
            continue
        selected[j]=[]
        for e in prices[j]:
            if used.isdisjoint(e):
                selected[j].append(e)
                used.update(e)
                if len(selected[j])==h:
                    break
    deg = {}
    for j,S in selected.items():
        assert len(S)==h and set(S)<=prices[j]
        for a,b in S:
            deg[a]=deg.get(a,0)+1
            deg[b]=deg.get(b,0)+1
    assert all(min(deg[a],deg[b])==1 for S in selected.values() for a,b in S)
    return len(centers)

def packs():
    cnt = marked = 0
    rng=Random(32)
    for m in (1600,2500,6400):
        pool = list(combinations(range(2*isqrt(m)+1),2))
        for j in range(6):
            star = {(j,b) for b in range(7,m+7)}
            nxt = {(j,b) for b in range(50,m+50)}
            dense = set(rng.sample(pool,m))
            sparse = {(i,m+i) for i in range(m)}
            marked += thin([dense,star,sparse,nxt],m)
            cnt += 1
    print('mixed lists and marked sets',cnt,marked)

def sizes():
    cnt = short = 0
    # Illustrative exact powers. Use a deliberately small thinning rate
    # and a very large fixed log coefficient for the asymptotic margins.
    p = F(1,2**16)
    for logN in (2**i for i in range(24,90)):
        u = 1024*logN
        m = logN**5
        for r in (u+1,2*u,3*u):
            assert r<=3*u
            b = p*m/(4*r)
            ok = b/(8*r**2)>10*logN
            assert ok == (p*logN>320*(r//logN)**3)
            if not ok:
                short += 1
                continue
            assert p*m/8 >= 3*u
            assert p*m/(2*r)>2
            cnt += 1
    assert cnt and short
    print('large-integer occupancy above and below the tail margin',cnt,short)

def masks():
    cnt = 0
    for n in range(12,62):
        for hits in range(n//4+1):
            for draws in range(n//2+1):
                avoid = F(comb(n-hits,draws),comb(n,draws))
                assert avoid>=(1-F(2*hits,n))**draws
                cnt += 1
    print('reserve miss checks',cnt)

if __name__ == '__main__':
    packs()
    sizes()
    masks()
