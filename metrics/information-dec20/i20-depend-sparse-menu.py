"""Parity-compressed stopped sweeps and full visible-bit threshold controls."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod

I = range(3)
X = list(product((0,1),repeat=3))  # 1 labels even parity


def put(x,i,v):
    return x[:i]+(v,)+x[i+1:]


def h(x):
    return sum(x)+2*int(not any(x))


weights = {x:F(5,4)**h(x) for x in X}
P = {x:w/sum(weights.values()) for x,w in weights.items()}


def row(x,i):
    a,b = [weights[put(x,i,v)] for v in range(2)]
    return b/(a+b)


def sign(x,i):
    return 1 if row(x,i)>F(1,2) else -1


def score(x,i):
    prob = row(x,i) if x[i] else 1-row(x,i)
    return 4*sign(x,i)*(2*x[i]-1)/prob


def mixed(x,i,j):
    return abs(sum((-1)**(u+v)*h(put(put(x,i,u),j,v))
                   for u,v in product((0,1),repeat=2)))


def sweep(order,A,rho,delta):
    t = rho*delta
    density = {x:F(1) for x in X}
    T = density.copy()
    cut = exitmass = F(0)
    for k,i in enumerate(order):
        prev = T
        T = {x:prev[x]*(1+t*score(x,i)) for x in X}
        out = {}
        for x in X:
            assert density[x]<=min(A,prev[x])
            avg = (1-row(x,i))*density[put(x,i,0)]+row(x,i)*density[put(x,i,1)]
            q = 1+delta*score(x,i)
            assert 0<q<2
            val = (1-rho)*density[x]+rho*q*avg
            gap = abs(min(prev[put(x,i,0)],A)-min(prev[put(x,i,1)],A))
            assert val<=2*A and val<=T[x]+2*rho*gap
            change = sum(abs(score(put(x,i,0),j)-score(put(x,i,1),j))
                         for j in order[:k])
            assert gap <= 2*A*t*change
            if T[x]>=A:
                exitmass += P[x]*val
                out[x]=F(0)
            else:
                cut += P[x]*max(0,val-T[x])
                out[x]=min(val,T[x])
        density = out
    assert cut+exitmass+sum(P[x]*density[x] for x in X)==1
    if delta==0:
        assert not cut and not exitmass
    return cut,exitmass


def visible():
    letters = range(8)
    parity = [(-1)**t.bit_count() for t in letters]
    bit = [[(-1)**(t>>j&1) for j in I] for t in letters]
    p = [[(1+F(e,9)*v)/8 for v in parity] for e in (1,-1,1)]
    q = [[a+F(e,64)*v for a,v in zip(row0,parity)] for row0,e in zip(p,(1,-1,1))]
    tables = {}
    means = [0,0]
    for x in product(letters, repeat=3):
        a,b,c = [bit[t] for t in x]
        g = 10**6*a[0]*c[1]+3*b[0]*b[1]+b[2]+a[2]*c[2]
        tab = tables.setdefault(g,[0,0])
        for i,r in enumerate((p,q)):
            prob = prod(r[j][x[j]] for j in I)
            means[i] += prob*g
            tab[i] += prob
    assert means[0]==means[1]
    # Equal local means need not give identical threshold probabilities.
    tail = [0,0]
    deviations = []
    for g in sorted(tables):
        tail = [a+b for a,b in zip(tail,tables[g])]
        deviations.append(abs(tail[0]-tail[1]))
    assert tail==[1,1] and 0<max(deviations)<F(1,10)
    return len(tables),max(deviations)


if __name__=='__main__':
    # log(5/4)<1/4, and the fourfold contrast exceeds log(25/16).
    assert sum(P[x]*mixed(x,i,j)/4 for x in X for i,j in combinations(I,2))<1
    assert {row(x,i) for x in X for i in I}=={F(4,9),F(5,9)}
    trials = [sweep(order,A,rho,delta) for order in permutations(I)
              for A,rho,delta in product([F(101,100),F(6,5),F(2)],
                                          [F(1,4),F(3,4)], [0,F(1,32)])]
    assert all(max(z)>0 for z in zip(*trials))
    print(len(trials),"sweeps; positive surplus and exit controls;",visible())
