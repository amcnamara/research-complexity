"""Exact noncommuting and cancellation controls for signed screening."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

repair = run_path(str(Path(__file__).resolve().parents[1] /
                      "information-dec20" / "i20-rank-repair.py"))
compile_signed = repair["compile_signed"]
mv = repair["mv"]
zero, one = F(0), F(1)


def costs(actions, n, z):
    nodes = [z]
    costs = []
    for j in range(n+1):
        costs.append(sum(sum(map(abs,node)) for node in nodes))
        if j < n:
            nodes = [mv(A,u) for A in actions for u in nodes]
    return costs


def screen(actions, n):
    k = len(actions[0])
    cols = [tuple(F(i == j) for i in range(k)) for j in range(k)]
    exact = sum(costs(actions,n,e)[-1] for e in cols)
    first = [tuple((s*t,) for t in e)+((zero,),) for s in (1,-1) for e in cols]
    first.append(((zero,),)*k+((one,),))
    inner = [tuple(row+(zero,) for row in A)+((zero,)*(k+1),) for A in actions]
    inner.append(((zero,)*(k+1),)*k+((zero,)*k+(one,),))
    last = [(e+(zero,),) for e in cols]+[((zero,)*k+(one,),)]
    _,_,G = compile_signed((one,),[first]+[inner]*n+[last],(one,),one)
    assert 1+2*exact <= G <= 2*(1+2*exact)
    assert G <= 2*(1+4*k*k) and exact <= 5*k*k
    return G


def emit(root,kernels,bits):
    dist={((),root):one}
    for layer in kernels:
        nxt=defaultdict(F)
        for (w,i),weight in dist.items():
            row=layer[i]
            assert sum(row.values())==1
            if bits:
                unit=2**bits
                winner=max(row,key=row.get)
                row={k:F(int(v*unit),unit) for k,v in row.items()}
                row[winner]+=1-sum(row.values())
            for (a,j),p in row.items():
                assert p>=0
                nxt[(w+(a,),j)]+=weight*p
        dist=nxt
    out=defaultdict(F)
    for (w,i),p in dist.items():
        out[w]+=p
    assert sum(out.values())==1
    return out


def prefix(t):
    actions=[((zero,one),(t,zero)),((zero,zero),(-t,one))]
    assert screen(actions,2)>0
    words=list(product(range(2),repeat=2))
    x=(zero,one)
    vals={w:mv(actions[w[1]],mv(actions[w[0]],x))[1] for w in words}
    assert list(vals.values())==[t,-t,zero,one]
    eps=F(1,8)
    root,sites,G=compile_signed(x,[actions]*2,x,eps/4)
    assert 1+2*t<=G<=(1+eps/4)*(1+2*t)
    exact=emit(root,sites,0)
    assert exact[0,0]>=2*t/(1+G)
    assert sum(abs(exact[w]-max(vals[w],0)/(1+t)) for w in words)<=eps/2
    K=max(len(row) for layer in sites for row in layer)
    b=0
    while 2**b<2*K*3/eps:
        b+=1
    rounded=emit(root,sites,b)
    assert sum(abs(exact[w]-rounded[w]) for w in words)<=eps
    assert 1-rounded[1,1]<=2*t+3*eps/4


def main():
    assert screen([((zero,),)],3)>=1
    for t in (F(1,2**10),F(1,2**140)):
        prefix(t)
    # A spare coordinate pair dies after two steps but gives a huge
    # intermediate cost on the second basis vector of that pair.
    q=50
    actions=[((F(1,q),zero,zero),(zero,zero,F((-1)**i)),(zero,zero,zero))
             for i in range(q)]
    z=(one,zero,one)
    c=costs(actions,2,z)
    assert c==[2,51,1]
    assert c[1]>5*3**2 and c[2]<=c[0]
    assert sum(c[1:])<=sum(c[:-1])
    # A direct test with a transient giving unweighted growth even
    # when the endpoint action is capped by a small constant.
    mats=[((zero,F(1,3)),(one,zero))]*3
    for z in [(one,zero),(zero,one),(one,-one)]:
        v=costs(mats,2,z)
        assert v[2]==3*v[0]
        assert v[1]+v[2]/2<=2*(v[0]+v[1]/2)
    assert screen(mats,2)>0
    print("zero action, two zero-prefix repairs, transient and three weighted shifts pass")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    main()
