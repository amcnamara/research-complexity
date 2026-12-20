"""Balanced pair entropy checks. No random search or floating-point solver."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt, log2

a,b = [1],[1]
for n in range(1,16):
    def partial(u,v,d):
        return sum(comb(n,r)*comb(n-r,k)*4**r*u[k]*v[n-r-k]
                   for r in range(0,n+1,d) for k in range(n-r+1)
                   if max(k,n-r-k)<n)
    x = partial(a,a,2)
    a.append(1+isqrt(1+x))
    y = a[-1]+partial(b,a,1)
    b.append((1+isqrt(1+4*y))//2)
    assert (a[n]-1)**2 <= 1+x < a[n]**2
    assert b[n]*(b[n]-1) <= y < b[n]*(b[n]+1)
assert a[:4]==[1,2,6,17] and b[:5]==[1,3,9,27,86]
assert a[15]==14784787
assert all(a[n]<=3**n for n in range(15))
print("bounds",a,b[:5])

# Six-site type with one out of three products reversed in each class.
m=6
full = (1<<m)-1
d0=7
def status(d,i):
    return 1-2*((d>>i)&1)
W=[x+((x^d)<<m) for x in range(64) for d in range(64)
   if ((d^d0)&7).bit_count()==((d^d0)>>3).bit_count()==1]
C=Counter(x^y for x in W for y in W)
assert len(W)==576 and sum(C.values())==len(W)**2
for s in range(4**m):
    crosses=(s^(s>>m))&full
    r=crosses.bit_count()
    count=2**m
    for group in (7,56):
        t=(group&crosses).bit_count()
        count*=0 if t%2 else comb(t,t//2)*comb(3-t,1-t//2)
    assert C[s]==count
    if count:
        assert r%2==0 and r<=4
        assert Q(count,len(W)**2)<=Q(3**6,12**2)**2*Q(1,2**m)*Q(4,9)**r*Q(5,9)**(m-r)
print("ordered pairs",sum(C.values()),"positive masks",len(C))
assert Q(2)**33*Q(5,27)**15*Q(6,5)**10 < Q(961,1000)**15
assert 2**8>3**5

# One crossing pair, two internal groups of size five with opposite d0,
# and independent orientation choices. Verify all local tables exactly.
def local(d,z,p):
    # Each term has one flipped site and four unflipped sites.
    out=[]
    for j in range(5):
        for bits in product((-1,1),repeat=4):
            w=Q(1,5)*p**bits.count(1)*(1-p)**bits.count(-1)
            signs=bits[:j]+(1,)+bits[j:]
            word=tuple((u*z,u*z*d*(-1 if i==j else 1))
                       for i,u in enumerate(signs))
            assert sum(x*y for x,y in word)==3*d
            if w:
                out.append((word,w))
    assert sum(w for _,w in out)==1
    return out

tests=0
for p in (Q(0),Q(1,5),Q(1,2)):
    tables=[Counter() for _ in range(12)]
    for z,t in product((-1,1),repeat=2):
        left=local(1,z,p)
        right=local(-1,t,p)
        assert z*t+z*(-t)==0
        for (u,wu),(v,wv) in product(left,right):
            word=((z,t),(z,-t))+u+v
            assert sum(x*y for x,y in word)==0
            assert sum(x*y*(-1 if i<2 else 1) for i,(x,y) in enumerate(word))==0
            w=wu*wv/4
            for table,pair in zip(tables,word):
                table[pair]+=w
            tests+=1
    for i,table in enumerate(tables):
        for x,y in product((-1,1),repeat=2):
            assert table[x,y]==(Q(1,4) if i<2 else
                                Q(2,5) if x*y==(1 if i<7 else -1) else Q(1,10))

def h(x):
    return -x*log2(x)-(1-x)*log2(1-x)
low=4/9+5/9*h(1/5)
high=low+4/9
e=1+low+16/5-2*(1+h(1/3))
assert .845<low<.846 and 1.208<e<1.209 and 1.289<high<1.290
print("anchor tests",tests,"entropy interval",low,e,high)
