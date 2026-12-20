"""Finite checks for j20-mix-background. Integer replica and atom tests."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, exp, sqrt

def signs(d):
    return list(product((-1,1),repeat=d))

def energy(x):
    return sum((1-2*((i*i+j*i+j)%3==1))*x[i]*x[j]
               for j in range(len(x)) for i in range(j))

def masks(d):
    # With score log(65/64)*energy, spectral width <= 2*(d-1)*log(65/64).
    words = signs(d)
    tests = 0
    for z in words:
        def combined(x):
            return energy(x)+energy(tuple(a*b for a,b in zip(x,z)))
        baseline = combined((1,)*d)
        for x in words:
            a = tuple(t if s==1 else 1 for t,s in zip(x,z))
            b = tuple(t if s==-1 else 1 for t,s in zip(x,z))
            assert combined(x)+baseline==combined(a)+combined(b)
            tests+=1
    return tests

def refresh():
    tests = 0
    for p in product((1,4,7), repeat=7):
        first = Counter({0:1})
        for t in p:
            nxt = Counter()
            for z,c in first.items():
                nxt[z+1] += t*c
                nxt[z-1] += (8-t)*c
            first=nxt
        # Randomly use a fair bit with probability 2 min(p,1-p).
        rec = Counter()
        mix = Counter({(0,0):1})
        for t in p:
            a = 2*min(t,8-t)
            nxt = Counter()
            for (k,z),c in mix.items():
                nxt[k+1,z] += a*c
                nxt[k,z+(1 if t>4 else -1)] += (8-a)*c
            mix=nxt
        for (k,z),c in mix.items():
            for i in range(k+1):
                rec[z+2*i-k] += c*comb(k,i)//(2**k)
        assert first==rec
        tests+=1
    return tests

def reciprocal():
    tests = 0
    for logits in product((1,3,8,100),repeat=4):
        var = [Fraction(4*t,(1+t)**2) for t in logits]
        for b in product((0,1,4),repeat=4):
            if not any(b):
                continue
            assert sum(w*z for w,z in zip(b,var))*sum(w/z for w,z in zip(b,var))>=sum(b)**2
            tests+=1
    return tests

def edge(m,r,c):
    # Histogram of T under the fair product using exact integers.
    step = Counter()
    for a,b in product(range(r+1),repeat=2):
        step[(2*a-r)*(2*b-r)] += comb(r,a)*comb(r,b)
    hist=Counter({0:1})
    for _ in range(m):
        fresh=Counter()
        for a,x in hist.items():
            for b,y in step.items():
                fresh[a+b] += x*y
        hist=fresh
    assert sum(hist.values()) == 4**(m*r)
    w = r*sqrt(m)/2
    weights={a:v for a,v in hist.items() if abs(a)<=w}
    base=sum(v for a,v in weights.items() if w-a<=r/c)/sum(weights.values())
    total=sum(weights.values())
    tilted={a:(v/total)*exp(c*(a-w)/r) for a,v in weights.items()}
    bias=sum(v for a,v in tilted.items() if w-a<=r/c)/sum(tilted.values())
    assert bias>base
    return m,r,round(base,5),round(bias,5)

if __name__ == "__main__":
    print("dense replicas",masks(7),"refresh",refresh(),"variance",reciprocal())
    for m in (64,128,256,512):
        print(edge(m,3,.25))
