"""Exact finite controls for the deterministic-design lower comparison."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, prod


def prior(counts):
    q = Counter()
    for k,n in enumerate(counts,1):
        for s in combinations(range(4),k):
            p = tuple(F(int(a in s),k) for a in range(3))
            q[p] += F(99*n,100*112*comb(4,k)) + (F(1,1000) if k <= 2 else 0)
    assert sum(q.values()) == 1
    return q


lo, hi = prior((4,0,108,0)), prior((0,48,0,64))
rows = sorted(lo.keys() | hi.keys())
mid = {p: (2*lo[p]+hi[p])/3 for p in rows}
diff = {p: hi[p]-lo[p] for p in rows}


def score(a):
    def point(t):
        return tuple(F(t)*int(i==a) for i in range(3))
    signed = {point(0): -3, point(F(1,2)): 4, point(1): -1}
    for p in signed:
        assert min(lo[p],hi[p]) >= F(1,1000)
    return signed


scores = [score(a) for a in range(3)]


@cache
def moments(letters):
    def get(law):
        return sum(w*prod(p[i] for i in letters) for p,w in law.items())
    return get(mid), get(diff), [get(s) for s in scores]


def terms(n):
    for k in range(n+1):
        for pool in combinations(range(n), k):
            for letters in product(range(3), repeat=k):
                yield tuple(3*r+a for r,a in zip(pool,letters)), letters


def add_product(out,left,right,sign=1):
    for x,a in left.items():
        if not a:
            continue
        for y,b in right.items():
            if b:
                out[tuple(sorted(x+y))] += sign*a*b


def polynomial(n):
    f, u = {}, Counter()
    g, h = [{} for _ in range(3)], [{} for _ in range(3)]
    for key,letters in terms(n):
        m,d,s = moments(tuple(sorted(letters)))
        k = len(key)
        f[key] = m
        u[key] = d
        if k <= 3:
            assert d == 0
        for a in range(3):
            if k <= 2:
                assert s[a] == int(letters == (a,))
            if s[a]:
                g[a][key] = s[a]
            if k in (3,4):
                h[a][key] = moments(tuple(sorted(letters+(a,))))[1]/(k+1)
    for a in range(3):
        add_product(u,g[a],h[a],-1)
    p = Counter({k:x for k,x in u.items() if len(k)<=5 and x})
    linear = {k:x for k,x in f.items() if len(k)==1}
    add_product(p,linear,{k:x for k,x in p.items() if len(k)==4},-1)
    for k,x in p.items():
        if x:
            assert len(k) in (4,5) and len({i//3 for i in k}) < len(k)
    # Multiply by F through degree five. Higher degrees are unrestricted.
    add_product(u,{k:x for k,x in f.items() if len(k)<=1},p,-1)
    assert all(len(k)>=6 or not v for k,v in u.items())
    return len(f), sum(bool(v) for v in p.values())


def incidence():
    cases = 0
    for first,second in product(range(16), repeat=2):
        pools = [first,15-first,second,15-second]
        for active in range(16):
            weights = [[12//r.bit_count() if (active & r) >> i & 1 else 0
                        for i in range(4)] for r in pools]
            lhs = sum(w[i]*w[j] for i,j in product(range(4), repeat=2) for w in weights)
            rhs = sum(sum(w)**2 for w in weights)
            assert lhs == rhs <= 4*144
            cases += 1
    return cases


def noise(l):
    eps = F(1,l**10)
    rho = []
    conv = 0
    for t in range(l+8):
        b = F(comb(l,t), 2**l)
        conv = (conv+b)/2
        rho.append((1-eps)*b + eps*conv)
    assert sum(rho)+rho[-1] == 1
    for h in range(1,7):
        delta = [sum((-1)**(h-j)*comb(h,j)*rho[t-j] for j in range(min(t,h)+1))
                 for t in range(l+8)]
        # After t=l+7 every shifted mass, hence each signed difference
        # and its weighted square, halves exactly at each new point.
        assert sum(delta)+delta[-1] == 0
        value = sum(x*x/p for x,p in zip(delta,rho)) + delta[-1]**2/rho[-1]
        assert 0 < value*l**h < (10**7)**h


if __name__ == "__main__":
    print("monomials and nonzero repeated corrections", [polynomial(n) for n in (4,5)])
    print("overlap patterns", incidence())
    for size in (16,32,64,128):
        noise(size)
    print("24 geometric tail sums with exact zero means")
