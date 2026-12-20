"""Tied right coordinates and support holes, with exact child products."""
from fractions import Fraction as F
from itertools import product
from collections import Counter


def marginal(law, f):
    t = Counter()
    for w,p in law.items():
        t[f(w)] += p
    return t


def join():
    # x drives the incoming history, y crosses the join, z crosses
    # the outgoing boundary. t is an independent very rare tag.
    law = {}
    for x,y,z,t in product((0,1),repeat=4):
        small = F(1,10**70)
        law[x,x,y,t,y,z,0,z] = (small if t else 1-small)/8
    for i in range(8):
        for j in range(i+1,8):
            for k in range(j+1,9):
                p = marginal(law,lambda w:w[i:j])
                q = marginal(law,lambda w:w[j:k])
                r = marginal(law,lambda w:(w[i:j],w[j:k]))
                for a,b in product(p,q):
                    assert r[a,b]/(p[a]*q[b]) in (0,1,2)

    A = marginal(law,lambda w:w[1:4])
    B = marginal(law,lambda w:w[4:7])
    AB = marginal(law,lambda w:(w[1:4],w[4:7]))
    s = lambda x: 1-2*x
    # Orthonormal coordinates (1, sign(y)) at the split.
    def right(b,i,l):
        return (1 if not i else s(b[0]))*(1 if not l else s(b[1]))

    def phi(b,i,l):
        return F(right(b,0,l)+(-1)**i*right(b,1,l),2)

    for i,j in product(range(2),repeat=2):
        for f,scale in ((right,2),(phi,1)):
            assert sum(B[b]*f(b,i,l)*f(b,j,l)
                       for b,l in product(B,range(2))) == scale*(i==j)

    # Contract the inherited test on the full suffix, without referring
    # to the true right coordinates. The left basis is (1,sign(x)).
    def left(a,i,r):
        return sum(p*(1 if not r else s(w[0]))
                   * (phi(w[4:7],i,0)+phi(w[4:7],i,1)*s(w[7]))
                   for w,p in law.items() if w[1:4]==a)/A[a]/8

    holes = 0
    for a,b in product(A,B):
        ratio = AB[a,b]/(A[a]*B[b])
        holes += ratio==0
        for r,l in product(range(2),repeat=2):
            j = 8*sum(left(a,i,r)*phi(b,i,l) for i in range(2))
            true = sum(p*(1 if not r else s(w[0]))*(1 if not l else s(w[7]))
                       for w,p in law.items() if (w[1:4],w[4:7])==(a,b))/(A[a]*B[b])
            assert j==true
            if (r,l)==(0,0):
                assert j==ratio
    print("positive marginal pairs",len(A)*len(B),"holes",holes)


def radial():
    values = [F(1,10**70),F(1,2),F(1),F(2),F(10**70)]
    for z,u,length,r in product(values,repeat=4):
        assert abs(min(z*r,z*length/u)-min(z*r,length))<=r*abs(z-u)
    print("radial comparisons",len(values)**4)


if __name__ == "__main__":
    join()
    radial()
