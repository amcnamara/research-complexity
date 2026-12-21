"""Exact finite transfer through a decomposition of an interacting Ising law."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import atanh, sqrt

Z = tuple(product((-1,1),repeat=4))
a = F(1,16)
p = (1-a*a)/2
assert 2*atanh(float(a*a)) < 1/64
A = ((F(3,5),F(-4,5)), (F(4,5),F(3,5)))  # unnormalized
def score(z):
    return sum(A[i][j]*z[i]*z[2+j] for i in range(2) for j in range(2))
def base(z):
    return (1+a*a*z[0]*z[2])*(1-a*a*z[1]*z[3])/16
def rival(z):
    return F(2)**(z[0]-z[3]+z[0]*z[1]-z[0]*z[3]+2*z[1]*z[2])
def compatible(z,r):
    return all(t==0 or t==v for v,t in zip(z,r))
def flip(z,s):
    return tuple(x*w for x,w in zip(z,s))
def bilinear(z,s):
    u = [(1+t)*x//2 for x,t in zip(z,s)]
    v = [(1-t)*x//2 for x,t in zip(z,s)]
    return sum(A[i][j]*(u[i]*v[2+j]+v[i]*u[2+j]) for i in range(2) for j in range(2))
def main():
    background, posterior = defaultdict(F), defaultdict(F)
    slices = masks = minors = vals = 0
    for h,k in product((-1,1),repeat=2):
        means = (h*a,k*a,h*a,-k*a)
        for r in product((-1,0,1),repeat=4):
            weight = F(1,4)
            for i,t in enumerate(r):
                weight *= p if t==0 else (1-p+t*means[i])/2
            legal = [z for z in Z if compatible(z,r)]
            q = {}
            for z in legal:
                background[z] += weight/len(legal)
                q[z] = rival(z)/base(z)
                posterior[z] += weight*q[z]/len(legal)
            slices += 1
            for s in Z:
                if flip(legal[0],s) not in q:
                    continue
                masks += 1
                b = sum(A[i][j]**2 for i in range(2) for j in range(2)
                        if r[i]==r[2+j]==0 and s[i]!=s[2+j])
                assert b >= 0
                pair = {z:q[z]*q[flip(z,s)] for z in legal}
                for z in legal:
                    assert score(z)-score(flip(z,s)) == 2*bilinear(z,s)
                    vals += 1
                    for w in legal:
                        u = tuple(x if e==1 else y for x,y,e in zip(z,w,s))
                        v = tuple(x if e!=1 else y for x,y,e in zip(z,w,s))
                        assert pair[z]*pair[w] == pair[u]*pair[v]
                        minors += 1
    assert all(background[z]==base(z) and posterior[z]==rival(z) for z in Z)
    print("records, masks, difference identities, product minors",slices,masks,vals,minors)
    drifts = []
    for k in (4,16,64,256,1024):
        # n=k^4. Head rank k², tail mass 1/k². Conditional mean shift
        # grows like k despite vanishing tail variance.
        n = k**4
        r = k**2
        shift = float(a*a)*sqrt(n-r)/k
        assert abs(shift-float(a*a)*sqrt(k*k-1)) < 1e-12
        assert (1-float(a)**4)/r < 1/r
        drifts.append(round(shift,6))
    print("tail means",drifts)

if __name__ == "__main__":
    main()
