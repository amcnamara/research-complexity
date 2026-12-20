"""Finite tests of the receiver-only boundary proof. Python 3.13."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, log2, prod
from pathlib import Path
import runpy

# 717d2ea1e uses rational entropy enclosures by integer powers.
parent = runpy.run_path(str(Path(__file__).with_name('i20-check-header.py')))
m, t, b, c = 100000, Q(1, 4096), Q(1, 2), Q(1, 100)
P = parent['P']
price = parent['price']
entropy = parent['entropy']
parent['cover']()
lower = price(Q(0), Q(1, 5), 5*(c+Q(6, m)))-Q(3, 2*P)
upper = price(b, b, Q(1, 5))+entropy(t/2)+Q(5, 2*P)
assert lower > Q(3, 4) > upper
print("interior comparisons", lower, upper)
assert Q(75503)-Q(5, 8) + Q(614400001, 2**31) < 75503


def mi(P, x, y, w=""):
    def h(keys):
        mass = defaultdict(Q)
        for row, z in P:
            mass[tuple(row[k] for k in keys)] += z
        return -sum(v*log2(v) for v in mass.values() if v)
    return h(w+x)+h(w+y)-h(w)-h(w+x+y)


def balance(n, a, g):
    # Test just the type, whose payload does not affect the header here.
    words = list(product((0, 1), repeat=n))
    l = n//2
    masks = [w for w in words if sum(w) == l]
    p = defaultdict(Q)
    for u in words:
        nbr = [s for s in masks if sum(i != j for i, j in zip(s, u)) == abs(sum(u)-l)]
        for x in words:
            weight = prod((z if v else 1-z) for v,z in zip(x, (a if w else g for w in u)))
            for s in nbr:
                p[s, x] += weight/(len(nbr)*2**n)
    px = {x: sum(p[s,x] for s in masks) for x in words}
    for s in masks:
        assert sum(p[s,x] for x in words) == Q(1, comb(n, l))
    for x in words:
        assert px[x] == prod((a+g)/2 if v else 1-(a+g)/2 for v in x)
    cost = sum(w*log2(w/(prod((z if v else 1-z) for v,z in
                zip(x, (a if bit else g for bit in s)))/2**n))
               for (s,x),w in p.items())
    radius = sum(comb(n,i)*abs(i-l) for i in range(n+1))/2**n
    scale = max(log2(v/w) for v,w in ((a,g),(g,a),(1-a,1-g),(1-g,1-a)))
    assert cost <= log2(n+1)+radius*scale+1e-10

    def bob(s,h):
        return Q(1+2*s[0]+h, 6)
    baseline = {h: sum(bob(s,h) for s in masks)/len(masks) for h in (0,1)}
    def d(s,h):
        u, v = bob(s,h), baseline[h]
        return u*log2(u/v)+(1-u)*log2((1-u)/(1-v))
    for s in masks:
        for h in (0,1):
            assert -1e-10 <= d(s,h) <= log2(len(masks))+1e-10
    for independent in (False,True):
        rows = []
        for (s,x),mass in p.items():
            if independent:
                mass = px[x]/len(masks)
            for seed in (0,1):
                ph = Q(1+((sum(x)+seed*x[0]) % 3), 4)
                for h in (0,1):
                    q = bob(s,h)
                    for z in (0,1):
                        rows.append((dict(s=s,x=x,h=h,b=z,c=seed),
                                     mass*(ph if h else 1-ph)*(q if z else 1-q)/2))
        assert sum(w for _,w in rows)==1
        mean = sum(w*d(row['s'],row['h']) for row,w in rows)
        assert mi(rows,"s","b","ch") <= mean+1e-10
        if independent:
            assert abs(mi(rows,"s","b","ch")-mean) < 1e-10
        for parity in (0,1):
            sub = [(r,w) for r,w in rows if (r['s'][0]+r['h']+r['c'])%2 == parity]
            z = sum(w for _,w in sub)
            sub = [(r,w/z) for r,w in sub]
            e = sum(w*d(r['s'],r['h']) for r,w in sub)
            assert mi(sub,"s","b","ch") <= e+1e-10
    return 4


tests = sum(balance(n,a,g) for n in range(2,6) for a,g in
            [(Q(1,10), Q(3,5)), (Q(1,10000), Q(1,4))])
print(tests, "conditional local-price checks after exact balancing")
