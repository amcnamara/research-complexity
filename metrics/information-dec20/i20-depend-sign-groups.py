"""Exact checks in binary-log units for unrelated aggregate statistics."""
from fractions import Fraction as F
from itertools import product
from functools import cache

alphabet=list(product((0,1),repeat=3))
words=list(product(range(8),repeat=4))
orient=tuple((-1)**sum(t) for t in alphabet)
types=((0,0,1,1),(0,1,0,1),(1,0,0,1))


def feature(j,c,t):
    a,b,d=alphabet[t]
    return (a-b+2*c*d+j*a*d, d+a*b+(j-1)*b*d)


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))


def step(g,t):
    return tuple(x+(i==t) for i,x in enumerate(g))


def change(w,i,t):
    return w[:i]+(t,)+w[i+1:]


@cache
def energy(j,w):
    x=[alphabet[t] for t in w]
    return sum(a[0]*a[2] for a in x)+sum(x[i][j]*x[(i+1)%4][(j+1)%3] for i in range(4))


@cache
def y(j,w):
    return tuple(sum(col) for col in zip(*(feature(j,types[j][i],t)
                                            for i,t in enumerate(w))))


def score(j,z):
    a,b=z
    return 0 if (a+b+j)%3==0 else 1+(a*a+2*b*b+j)%11


@cache
def delta(j,c,g):
    d=(0,0)
    for t,l in enumerate(g):
        h=sub(feature(j,c,t),feature(j,c,0))
        d=add(d,tuple(l*a for a in h))
    return d


def shifted(j,c,g,w):
    return 2**energy(j,w)*score(j,sub(y(j,w),delta(j,c,g)))


def factor(j,g,w,i):
    u=energy(j,change(w,i,0))
    d=sum(l*(energy(j,change(w,i,t))-u) for t,l in enumerate(g))
    return F(2)**(-d)


def weight(g,w,i):
    return sum(shifted(j,types[j][i],g,w)*factor(j,g,w,i) for j in range(3))


def check():
    cases=null=cycles=0
    GS=[(0,)*8,(0,-1,1,0,1,0,-1,0)]
    for w in words:
        for i in range(4):
            if w[i]:
                continue
            for g in GS:
                a=weight(g,w,i)
                assert weight(add(g,orient),w,i)==a
                cycles+=1
                for t in range(8):
                    assert weight(step(g,t),change(w,i,t),i)==a
                    cases+=1
                    null+=a==0
    assert null>0
    return cases,cycles,null


def sample():
    count=0
    GS=[(0,)*8,(0,-1,1,0,1,0,-1,0)]
    for w in words[::29]:
        v={(j,c,g):shifted(j,c,g,w) for j,c,g in product(range(3),range(2),GS)}
        z=sum(v.values())
        if z==0:
            continue
        for i,g in product(range(4),GS):
            mean=sum(F(b,z)*factor(j,g,w,i) for (j,c,h),b in v.items()
                     if h==g and types[j][i]==c)
            assert z*mean==weight(g,w,i)
            count+=1
    return count


def edits():
    cases=0
    for j,c,t in product(range(3),range(2),range(1,8)):
        g=step((0,)*8,t)
        dest={}
        left=0
        for w in words:
            for i,x in enumerate(w):
                if x==t and types[j][i]==c:
                    v=change(w,i,0)
                    assert sub(y(j,w),delta(j,c,g))==y(j,v)
                    assert shifted(j,c,g,w)<=8*shifted(j,c,(0,)*8,v)
                    dest[v]=dest.get(v,0)+1
                    left+=shifted(j,c,g,w)
                    cases+=1
        assert max(dest.values())<=2
        assert left<=16*sum(shifted(j,c,(0,)*8,w) for w in words)
    return cases


if __name__=="__main__":
    print("transports, cycles, zero",check(),"samples",sample(),"edits",edits())
