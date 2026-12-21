"""Exact finite sign counts with floating score evaluations. No Monte Carlo."""
from math import asin, comb, factorial, exp, fsum, log, pi, sqrt
from itertools import product
from functools import lru_cache


@lru_cache(None)
def sums(m):
    out=[(2*j-m, comb(m,j)/2**m) for j in range(m+1)]
    assert sum(comb(m,j) for j in range(m+1))==2**m
    return out


def compare(rows):
    data=[(p,exp(-a*a/2),exp(-b*b/2)) for p,a,b in rows if p]
    za=fsum(p*f for p,f,g in data)
    zb=fsum(p*g for p,f,g in data)
    assert min(za,zb)>.60
    tv=fsum(p*abs(f/za-g/zb) for p,f,g in data)/(2)
    skl=fsum(p*(f/za-g/zb)*log(f/g) for p,f,g in data if f and g)
    return tv,skl


def angular(t):
    return 2/pi*asin(sqrt((1-t*t)/(9-t*t)))


def diagonal(r,k):
    # Two diagonal sign frames differing by k column signs.
    return compare((p*q,(x+y)/sqrt(r),(x-y)/sqrt(r))
                   for x,p in sums(r-k) for y,q in sums(k))


def spike(r,t):
    # Change just one left column. The new tangent has 3/4 mass at zero.
    co,si=(1-t*t)/(1+t*t),2*t/(1+t*t)
    d=2*t/sqrt((1+t*t)*r)
    def rows():
        for x,y,u,v,a,b in product((-1,1),repeat=6):
            f=x*(a+b)/sqrt(2)
            g=y*(a-b)/sqrt(2)
            h=(u+v)*(a+b)/2
            for z,p in sums(r-2):
                yield p/64,(z+f+g)/sqrt(r),(z+co*f+si*h+g)/sqrt(r)
    tv,skl=compare(rows())
    assert d/12<tv<2*d and 0<=skl<=12*d*d
    return tv/d


def checks():
    # Exact rank-one failure: a single matched product has constant square.
    assert diagonal(2,1)[0]>.1
    assert compare([(0.5,1,1),(0.5,1,-1)])==(0.,0.)
    count=0
    maxerr=0
    for r in (8,16,32,64,128,256,512):
        for j in range(9):
            k=j*r//8
            rho=1-2*k/r
            d=sqrt(2-2*abs(rho))
            tv,kl=diagonal(r,k)
            assert d/12<=tv+1e-14 and tv<=2*d+1e-14
            assert kl<=12*d*d+1e-14
            if abs(rho)<=.5:
                assert tv>.1
            if r==512:
                maxerr=max(maxerr,abs(tv-angular(rho)))
            count+=1
    assert maxerr<.002
    print("diagonal pairs",count,"final angular error",maxerr)
    tangent=1/(4*sqrt(pi))
    count=0
    for r in (8,16,32,64,128,256,512):
        for j in (3,6,9,12,15):
            value=spike(r,2.**(-j))
            count+=1
    assert abs(tangent-value)<.002
    print("spiky perturbations",count,"final ratio",value,"limit",tangent)
    # Uniform macroscopic and local separation margins in the hand proof.
    assert angular(.5)>.18 and 1/(6*sqrt(pi))>1/12
    # Spherical mgf coefficient bound via exact integer recurrence.
    count=0
    for d in range(1,65):
        for j in range(1,33):
            a=b=1
            for k in range(j):
                a*=2*k+1
                b*=d+2*k
            assert a*(2*d)**j * factorial(j) <= b * factorial(2*j)
            count+=1
    print("spherical moment comparisons",count)


if __name__=="__main__":
    checks()
