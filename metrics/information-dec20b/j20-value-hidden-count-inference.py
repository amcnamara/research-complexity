"""Rational transposition tests and count-conditioned cylinder inference."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def blockcount(x,d):
    return sum(all(x[i:i+d]) for i in range(0,len(x),d))


def levels(n,q,k):
    return comb(n,k)*q**k*(1-q)**(n-k)


def gaps(n,d):
    # Direct full-word tests against the finite-difference formulas.
    q = F(1,2**d)
    mu = d*(F(1,2)-q)/(1-q)
    c = d-mu
    intercept = d+F(d-2,2)+(n-2)*mu
    N = d*n
    powers = range(min(n-1,4))
    hist = Counter()
    swaps = Counter()
    counts = Counter()
    for x in product(range(2),repeat=N):
        h = sum(x)
        k = blockcount(x,d)
        z = list(x)
        z[1],z[d] = z[d],z[1]
        swaps[k,blockcount(z,d)] += 1
        hist[k,h] += (1-x[0])*(x[d]-x[1])
        if x[:2]==(0,0) and all(x[d:2*d]):
            counts[k-1,h] += 1
    for k in range(n-1):
        m = sum(r for (i,_),r in counts.items() if i==k)
        assert F(m,2**N)==q*levels(n-2,q,k)/4
        assert sum(h*r for (i,h),r in counts.items() if i==k)==m*(intercept+c*k)
    tests=0
    for k0 in range(n+2):
        f = [int(j==k0) if k0<=n else 1 for j in range(n+1)]
        for l in powers:
            a = sum(f[k]*comb(h,l)*v for (k,h),v in hist.items())
            b = sum((f[k+1]-f[k])*comb(h,l)*v for (k,h),v in counts.items())
            assert a==b
            tests+=1
        a = sum(f[k]*(intercept+c*(k-F(1,2))-h)*v for (k,h),v in hist.items())
        b = sum((f[k+1]+f[k])*c*v/2 for (k,h),v in counts.items())
        assert a==b
        change = sum(abs(f[k]-f[j])*r for (k,j),r in swaps.items())
        variation = sum(abs(f[k+1]-f[k])*v for (k,h),v in counts.items())
        assert change==8*(1-2*q)*variation
        tests+=2
    return tests


def cylinder(d,n):
    # 2 means unobserved. Compare all coefficient vectors with enumeration.
    N=d*n
    hist = Counter()
    for x in product((0,1),repeat=N):
        k = blockcount(x,d)
        for y in product(*[(a,2) for a in x]):
            hist[y,k]+=1
    tests=0
    for y in product((0,1,2),repeat=N):
        coef=[1]
        for i in range(0,N,d):
            s = y[i:i+d]
            a = int(0 not in s)
            b = 2**s.count(2)-a
            out = [0]*(len(coef)+1)
            for k,v in enumerate(coef):
                out[k] += b*v
                out[k+1] += a*v
            coef = out
        assert coef==[hist[y,k] for k in range(n+1)]
        tests+=1
    return tests


if __name__=="__main__":
    print("contrasts",sum(gaps(n,d) for n,d in [(2,2),(3,2),(5,2),(6,2),(4,3),(3,4)]))
    print("cylinders",cylinder(2,4)+cylinder(3,2))
