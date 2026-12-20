"""Exact common-neighbor, leverage, and affinity controls."""
from fractions import Fraction as F
from itertools import combinations, product
from math import sumprod


def incidence(q):
    # Projective plane with a prime number q of field elements.
    points = [(1,i,j) for i,j in product(range(q),repeat=2)]
    points += [(0,1,j) for j in range(q)] + [(0,0,1)]
    v = q*q+q+1
    assert len(points)==v
    nbr = [{j for j,y in enumerate(points) if sumprod(x,y)%q==0} for x in points]
    assert all(len(a)==q+1 for a in nbr)
    assert all(len(a & b)==1 for a,b in combinations(nbr,2))

    # All four cross coefficients equal. Both row and column copies included.
    # Within one half the Gram is 2u(qI+11') tensored with the 2x2 ones.
    eff = lambda t: t/(1+t)
    def row(u):
        return ((v-1)*eff(4*u*q)+eff(4*u*(q+v)))/(2*v)
    def reduced(u,k):
        # Delete all but one sign on k vertices on a single side.
        return ((k-1)*eff(2*u*q)+eff(2*u*(q+k)))/k
    delta = F(1,3000)
    lo,hi = F(0),F(1)
    for _ in range(80):
        mid = (lo+hi)/2
        if row(mid)>delta:
            hi = mid
        else:
            lo = mid
    assert row(lo)<=delta<=row(hi)
    assert 2*(q+1)*hi < 4*delta
    for u in (lo,hi,F(1,2**160),F(2**160)):
        energy = 2*u*(q+1)
        fourth = 8*u*u*((q+1)**2+v-1)
        assert energy**2 <= row(u)*(energy+fourth)
        assert fourth <= 4*energy**2
        assert all(reduced(u,k) >= row(u) for k in range(1,v+1))
    print("vertices, degree, row deletions",2*v,q+1,4*v)


def affinity():
    # 4-cycle: excluded by codegree one, covered by codegree two.
    # Diamond with an extra leaf: still codegree two. Third example is a star.
    graphs = [
        (4,[(0,1),(1,2),(2,3),(3,0)],2),
        (5,[(0,1),(1,2),(2,3),(3,0),(0,2),(0,4)],2),
        (5,[(0,j) for j in range(1,5)],1)]
    cases = 0
    for n,edges,b in graphs:
        nb = [set() for _ in range(n)]
        for i,j in edges:
            nb[i].add(j)
            nb[j].add(i)
        assert max(len(a&c) for a,c in combinations(nb,2))==b
        k = max(len(s) for j in range(n+1) for s in combinations(range(n),j)
                if all(r not in nb[t] for r,t in combinations(s,2)))
        for scale in (0,1,257):
            entries = []
            for w in product((-1,1),repeat=2*n):
                score = sum((i%3-1)*w[i] for i in range(2*n))
                score += sum(scale*w[2*i+a]*w[2*j+c]*(-1)**(i+j+a*c)
                             for i,j in edges for a,c in product(range(2),repeat=2))
                entries.append((score,sum(w[2*i]==w[2*i+1] for i in range(n))))
            offset = min(s for s,m in entries)
            norm = sum(1 << (2*(s-offset)) for s,m in entries)
            for a,c in ((2,1),(1,2),(10**9+1,10**9),(10**9,1),(1,10**9)):
                size = 2*(a*a+c*c)
                overlap = sum((a**m*c**(n-m)) << (s-offset) for s,m in entries)
                squared = F(overlap**2,norm*size**n)
                # Exact largest singular value squared of the root probability matrix.
                ceiling = F((a+c)**2,size)**k
                assert 0 < squared <= ceiling < 1
                cases += 1
    print("exact affinity inequalities",cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for q in (2,3,5,11,17):
        incidence(q)
    affinity()
