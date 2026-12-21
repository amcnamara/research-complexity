"""Exact controls: observable Jordan block with a rare symbol and a real sensitivity recursion."""
from fractions import Fraction as F
from itertools import product


def rare(k):
    e, half = F(1,2**k), F(1,2)
    p = half, half-e, e
    u,v = (0,e,e-half), (-half,half-e,e)
    idx = range(3)
    def dot(a,b):
        return sum(x*y for x,y in zip(a,b))
    assert dot(p,u) == dot(v,u) == sum(v) == 0
    P = [[half*(int(i==j)+p[j]+u[i]*v[j]) for j in idx] for i in idx]
    assert all(sum(row)==1 and min(row)>0 for row in P)
    assert all(dot(p,col)==val for col,val in zip(zip(*P),p))
    x = [0,0,1]
    seq = []
    for t in range(10):
        cov = e*(x[2]-e)
        assert cov == e*(1-e+t*u[2]*v[2])*half**t
        seq.append(e*x[2])
        x = [dot(row,x) for row in P]
    assert P[2][2]-e >= F(1,4)
    a,b,c,d,f = seq[1:6]
    assert a*c*f+2*b*c*d-a*d*d-b*b*f-c**3 != 0


def compare(size, spin, small):
    # T is size squared. Keep a common sign innovation for both evolutions.
    mu,h,c = F(1,5), F(1,2*size), F(1,2**small*size)
    rho, s = spin*mu+h, spin*(1-F(1,size**2))
    cases = 0
    for x0,z0 in [(1,0),(0,1)]:
        norm = diff = var = 0
        paths = [(x0,z0,x0,z0,0,1)]
        for _ in range(size**2):
            nxt = []
            for x,z,a,b,r,p in paths:
                var += p*h**2*(z-b)**2/(1-mu**2)
                for y in (-1,1):
                    u = y/(1+y*mu)
                    v = (rho+y*s)/(1+y*mu)
                    nxt.append((x+h*u*z,c*u*x+v*z,a+h*u*b,v*b,
                                v*r+u*x/size,p*(1+y*mu)/2))
            paths = nxt
        for x,z,a,b,r,p in paths:
            assert z-b == size*c*r
            norm += p*(x*x+z*z+r*r)
            diff += p*(x-a)**2
            cases += 1
        assert diff == var
        assert norm < 100
    return cases


if __name__ == "__main__":
    for k in (4,12,128,512):
        rare(k)
    count = sum(compare(m,spin,k) for m,spin,k in product((2,3),(-1,1),(1,20,80)))
    print("four rare laws and",count,"coupled word paths")
