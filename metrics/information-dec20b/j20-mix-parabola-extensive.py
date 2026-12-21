"""Independent counts for five visible addends. Python 3.13, standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, prod

def completions(k, n):
    # Inclusion/exclusion for five bounded registers of n bits.
    return sum((-1)**j * comb(5,j) * comb(k-j*(1<<n)+4,4)
               for j in range(6) if k >= j*(1<<n))

def subset_sums(mask):
    # Polynomial coefficients in one side, k_j equal weights 2^j.
    w = {0: 1}
    for j,k in enumerate(mask):
        if not k:
            continue
        out=Counter()
        for val,count in w.items():
            for i in range(k+1):
                out[val+(i<<j)]+=count*comb(k,i)
        w=out
    assert sum(w.values())==1<<sum(mask)
    assert max(w.values())<=1<<(sum(mask)-sum(k>0 for k in mask))
    return w

def check(m):
    d=2*m+1
    req=[x*x+(1<<(d-2)) for x in range(1<<m)]
    size=sum(completions(u,d) for u in req)
    if d>=4:
        assert size>=1<<(m+4*d-16)
    assert size<=1<<(m+4*d)
    pairs=fibers=capacity=orbits=0
    for counts in product(range(6),repeat=d):
        mult=prod(comb(5,k) for k in counts)
        h=sum(k in (0,5) for k in counts)
        weight=sum(k<<j for j,k in enumerate(counts))
        a=subset_sums(tuple(5-k for k in counts))
        b=subset_sums(counts)
        for t in range(1<<m):
            orbits+=1
            by=Counter()
            for x,u in enumerate(req):
                v=req[x^t]
                if (u+v-weight)%2:
                    continue
                c=(u+v-weight)//2
                e=u-c
                assert c+weight-e==v
                ways=a.get(c,0)*b.get(e,0)
                if not ways:
                    continue
                assert ways<=1<<(3*d+h)
                key=x&~t if t else 0
                if t:
                    diff=(x&t)-((x^t)&t)
                    assert diff!=0
                    assert 2*e-weight==diff*(2*key+(x&t)+((x^t)&t))
                by[key]+=ways
            peak=max(by.values(),default=0)
            bound=1<<((t.bit_count() if t else m)+3*d+h)
            assert peak<=bound
            pairs+=mult*sum(by.values())
            fibers+=mult*peak
            capacity+=mult*bound
    assert pairs==size**2
    assert capacity==(3**m-1+2**m)*272**d
    print("m, orbits, size, pairs, max-fiber sum",m,orbits,size,pairs,fibers)
    return size,pairs,fibers

# Auxiliary m=1,d=3 is below the length used for the analytic bound.
small=check(1)
check(2)

# Direct uncompressed verification at m=1.
words=[]
for w in range(1<<16):
    x=w&1
    if sum((w>>(1+3*j))&7 for j in range(5))==x*x+2:
        words.append(w)
A,B={},{}
masks=defaultdict(Counter)
for w,u in product(words,repeat=2):
    s=w^u
    key=0 if not s&1 else (w&1)&~s
    assert A.setdefault((s,w&~s),key)==key
    assert B.setdefault((s,w&s),key)==key
    masks[s][key]+=1
assert small==(len(words),len(words)**2,sum(max(x.values()) for x in masks.values()))

# Nonconstant shared values on m=2: all 16 ordered input pairs.
for x,y in product(range(4),repeat=2):
    t=x^y
    if t:
        b,bp=x&t,y&t
        assert (x*x-y*y)//(b-bp)-b-bp==2*(x&~t)
for m in range(2,1025):
    ratio=F((3**m-1+2**m)*272**(2*m+1),4**(m+4*(2*m+1)-16))
    assert ratio<=2**34*F(867,1024)**m
assert ratio< F(1,2**210)
print("decay checks",1023)
