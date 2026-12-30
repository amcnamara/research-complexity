"""Exact replay of two-dimensional padding, with only visible payments used."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd


def det(x, y):
    return x[0]*y[1]-x[1]*y[0]


def solve(basis, v):
    x, y = basis
    return (Q(det(v, y), det(x, y)), Q(det(x, v), det(x, y)))


def image(g, z):
    return tuple(sum(c[j]*x for c, x in zip(g, z)) for j in range(2))


def basis_lifts(g):
    # All generators on the same line can be put at a common signed end.
    dirs = {}
    for x,y in g:
        a = gcd(x,y)
        if a:
            s = 1 if x>0 or (x==0 and y>0) else -1
            dirs[(s*x//a,s*y//a)] = len(dirs)
    order = list(dirs)
    for signs in product((-1,1),repeat=len(dirs)):
        u = []
        for x,y in g:
            a = gcd(x,y)
            if not a:
                u.append(0)
                continue
            s = 1 if x>0 or (x==0 and y>0) else -1
            u.append(s*signs[order.index((s*x//a,s*y//a))])
        yield image(g,u),u


def check(t,p,q,mode):
    # Weight X=1+z/128. Left minus right amount equals 127*z/128.
    edges=list(product(range(p),range(q)))
    axes=[(i,l,j) for i in range(-1,t) for l,j in edges]
    def coeff(i,l,j):
        if i == -1:
            return [(1,0),(0,1),(1,1),(1,-1)][(3*l+j)%4] if mode!=1 else (0,0)
        if mode==0:
            return (0,0)
        # A difference of end potentials, so allocations with equal totals agree.
        x,y=((i+l)%3)-1,((2*i+j)%3)-1
        return x*127, y*127
    g=[coeff(*a) for a in axes]
    candidates=list(basis_lifts(g))
    pair=max(combinations(candidates,2),key=lambda r:abs(det(r[0][0],r[1][0])))
    basis,U=zip(*pair)
    L=[solve(basis,c) for c in g]
    assert all(sum(abs(x[j]) for x in L)==1 for j in range(2))
    def bad(a, K):
        i,l,j=a
        z,A,B=K
        return l in A and j in B if i==-1 else i==z
    def mass(K):
        return sum(abs(x)+abs(y) for a,(x,y) in zip(axes,L) if bad(a,K))
    group=min(product(range(t),combinations(range(p),2),combinations(range(q),2)),key=mass)
    assert mass(group)<=Q(1,3)
    z,A,B=group
    cell=list(product(A,B))
    def extend(u):
        result=[]
        for k, (i,l,j) in enumerate(axes):
            if not bad(axes[k],group):
                result.append(u[k])
            elif i==z and (l,j) not in cell:
                result.append(Q(u[l*q+j],127)*(1 if l not in A else -1))
            else:
                result.append(0)
        return result
    free=list(map(extend,U))
    shifted=[image(L,col) for col in free]
    assert det(*shifted)
    seen={}
    words=list(product((0,1),repeat=4))
    for signs in [*product((-1,1),repeat=8),(0,)*8,(0,)*4+(1,-1,-1,1)]:
        W={e:128+signs[k] for k,e in enumerate(cell)}
        D={e:signs[4+k]*W[e] for k,e in enumerate(cell)}
        frozen=[signs[cell.index((l,j))] if i==-1 and (l,j) in cell else
                Q(D[l,j],127) if i==z and (l,j) in cell else 0 for i,l,j in axes]
        c=solve(shifted,image(L,frozen))
        assert sum(map(abs,c))<=Q(2,3)
        out=[a-b*c[0]-d*c[1] for a,b,d in zip(frozen,*free)]
        assert image(g,out)==(0,0)
        visible=(tuple(W.values()),tuple(sum(D[l,j] for j in B) for l in A),
                 tuple(sum(D[l,j] for l in A) for j in B))
        assert seen.setdefault(visible,c)==c
        weights={e:128+out[k] for k,e in enumerate(edges)}
        assert all(127<=x<=129 for x in weights.values())
        paid={}
        for k,(i,l,j) in enumerate(axes):
            if i==-1: continue
            val=127*out[k]
            if i==z and (l,j) not in cell:
                val+=128*(1 if l not in A else -1)
            assert abs(val)<=weights[l,j]
            if i==z: paid[l,j]=val
        def loss(E,X,d,word):
            v=dict(zip(A,word[:2]))
            w=dict(zip(B,word[2:]))
            return sum((X[l,j]+d[l,j])*v.get(l,0)+(X[l,j]-d[l,j])*w.get(j,0)
                       -2*X[l,j]*v.get(l,0)*w.get(j,0) for l,j in E)
        assert all(loss(edges,weights,paid,b)==loss(cell,W,D,b) for b in words)
    assert len(seen)<258
    return len(seen), 258*len(words)


if __name__=="__main__":
    for shape in [(6,6,4),(6,12,2)]:
        for mode in range(3):
            print(shape,mode,check(*shape,mode))
