"""Exact marginal and support checks, with floating-point entropy diagnostics."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import cosh, fsum, log, sqrt, exp, prod

r = 4
letters = range(8)
I = range(r)
X = list(product(letters,repeat=r))


def sign(t):
    return (-1)**t.bit_count()


def bias(x):
    # Product parity bias 1/3, then global parity tilt 1/2.
    y = [sign(t) for t in x]
    return prod(3+u for u in y)*(2+prod(y))


def hub(x):
    return 2**sum((x[j+1]&1)*x[j].bit_count() for j in (0,2))


def singular(x):
    return bias(x)*int(x[0]==0 and x[1]!=0)


def compare(fn,rival):
    raw = {x:fn(x) for x in X if fn(x)}
    total = sum(raw.values())
    P = {x:a/total for x,a in raw.items()}
    Qweight = {x:rival(x) for x in X}
    Qsum = sum(Qweight.values())
    Q = {x:a/Qsum for x,a in Qweight.items()}
    overlap = {x:min(P[x],Q[x]) for x in P if Q[x]}
    a = fsum(overlap.values())
    assert a>0
    extra = -2*a*log(a)-(1-a)*log(1-a) if a<1 else 0
    G,scales = [0],[]
    positive = skipped = zeros = 0
    for m in range(1,r+1):
        profile = []
        for S in combinations(I,m):
            T = [i for i in I if i not in S]
            cells = defaultdict(list)
            for x in P:
                cells[tuple(x[i] for i in T)].append(x)
            skipped += 8**len(T)-len(cells)
            positive += len(cells)
            tc = condH = score = weighted = 0.
            for z,cell in cells.items():
                Z = sum(raw[x] for x in cell)
                counts = {i:Counter() for i in S}
                for x in cell:
                    for i in S:
                        counts[i][x[i]]+=raw[x]
                k=0.
                for i,tab in counts.items():
                    if len(tab)<8:
                        zeros+=1
                        continue
                    odds = F(prod(tab[t] for t in letters if sign(t)==1),
                             prod(tab[t] for t in letters if sign(t)==-1))
                    if fn==hub:
                        expected = F(250,243) if i%2==0 and i+1 in S else F(1)
                        assert odds==expected
                    if fn==bias:
                        phase=prod(sign(t) for t in z)
                        corr=F(phase,2*3**(m-1))
                        assert odds==(2*(1+corr)/(1-corr))**4
                    k+=min(tab.values())/Z*(1-1/cosh(log(odds)/2))/16
                for x in cell:
                    v=Z/total*prod(counts[i][x[i]]/Z for i in S)
                    tc+=P[x]*log(P[x]/v)
                    condH+=P[x]*log(Z/raw[x])
                    score+=overlap.get(x,0)*k
                    weighted+=sqrt(v*Q[x])*exp(k)
            assert weighted<=1+1e-10
            assert 2*score<=tc+extra+1e-10
            profile.append((condH/m,tc/m,score/m))
        g,e,k = [fsum(v)/len(v) for v in zip(*profile)]
        assert abs(e-(m-1)*(g-G[-1]))<1e-10
        G.append(g)
        scales.append((e,k))
    h=fsum(2*scales[m-1][1]/(m-1) for m in range(2,r+1))
    assert h<=G[-1]-G[1]+(1-1/r)*extra+1e-10
    return positive,skipped,zeros


if __name__=='__main__':
    for target,rival in ((bias,hub),(hub,hub),(singular,hub),
                         (bias,lambda x:hub(x)*int(x[0]==0))):
        print(target.__name__,rival.__name__,compare(target,rival))
