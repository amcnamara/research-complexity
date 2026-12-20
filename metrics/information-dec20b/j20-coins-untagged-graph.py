"""Exact controls for a graph with dependent choices of disjoint edges."""
from fractions import Fraction as F
from itertools import product
from math import prod


def graph(edges):
    m = len(edges)
    neigh = [{j for j,f in enumerate(edges) if j!=i and set(f)&set(e)}
             for i,e in enumerate(edges)]
    p = [F(1,2**(1+len(n))) for n in neigh]
    weights = []
    for bits in product(range(2), repeat=m):
        w = [F(bits[i]*prod(1-bits[j] for j in neigh[i]),1)/p[i] for i in range(m)]
        assert all(not (w[i] and w[j]) for i in range(m) for j in neigh[i])
        weights.append(w)
    cov = [[sum((w[i]-1)*(w[j]-1) for w in weights)/len(weights)
            for i in range(m)] for j in range(m)]
    assert all(sum(w[i] for w in weights)==len(weights) for i in range(m))
    assert any(cov[i][j] for i in range(m) for j in neigh[i])
    for i in range(m):
        assert cov[i][i] == 1/p[i]-1
    # Enumerate all site signs. Distinct products are orthogonal.
    N = max(max(e) for e in edges)+1
    meansq = increase = F()
    for x in product((-1,1),repeat=N):
        a = [(i+1)*prod(x[j] for j in e) for i,e in enumerate(edges)]
        S = sum(a)
        vals = [sum(i*j for i,j in zip(a,w)) for w in weights]
        assert sum(vals)==len(vals)*S
        inc = sum((t-S)**2 for t in vals)/len(vals)
        assert inc==sum(cov[i][j]*a[i]*a[j] for i in range(m) for j in range(m))
        increase += inc
        meansq += sum(t*t for t in vals)/len(vals)
    assert increase==2**N*sum((i+1)**2*(1/p[i]-1) for i in range(m))
    assert meansq==2**N*sum((i+1)**2/p[i] for i in range(m))
    return len(weights)*2**N


def lift():
    rho = F(3,5)
    S = [-1,1]
    val = F(4,5)
    total = 0
    for a in product(S,repeat=3):
        def local(x,y,selected):
            theta = int(x==selected)/val
            b = -(1-rho**2)/rho/val
            return 2*theta*(y-rho*x)+x*b if y else -x*b
        def H(x,y):
            return prod(local(u,v,b) for u,v,b in zip(x,y,a))
        for x,w in product(product(S,repeat=3),repeat=2):
            avg = sum(H(x,[u*v for u,v in zip(bits,w)])
                      for bits in product([0,1],repeat=3))/8
            assert avg == (prod((z-rho*h)/val for z,h in zip(w,x)) if x==a else 0)
            total += 1
        for y in product([-1,0,1],repeat=3):
            assert sum(H(x,y)*prod((1+rho*u*v)/2 for u,v in zip(x,y))
                       for x in product(S,repeat=3))==0
            total += 1
    return total


def panel():
    # Nontrivial dependence on a single noisy observed site.
    total = 0
    for x in [-1,1]:
        for y in [-1,0,1]:
            # g(w)=w/2 on the panel. Source crossover 1/5.
            m = F(y,2) if y else F(3*x,10)
            for signs in product([-1,1],repeat=4):
                target = (1+m*prod(signs))/16
                alg = F(1,8)*(1+prod(signs)*m)/2
                assert 0<=alg==target
                total += 1
    return total


if __name__ == "__main__":
    cyc = [(j,(j+1)%6) for j in range(6)]
    mixed = [(0,1,2),(1,2),(2,3),(0,4),(5,),(1,4,5),(2,5)]
    print("thinned cells",graph(cyc)+graph(mixed),"lift tests",lift(),"panel",panel())
