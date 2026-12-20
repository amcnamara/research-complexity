"""Small exact log-weight and predictor checks. Scores are in bits."""
from itertools import product
from fractions import Fraction as F

words=list(product((0,1),repeat=3))
zero=words[0]
pi=tuple((-1)**sum(t) for t in words)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))


def row_test(scale):
    u=(1,-1,2,0,1,2)
    v=(2,0,1,-1,0,1)
    def field(a,x):
        return scale*dot(a,u)*dot(u,x)-dot(a,v)*dot(v,x)
    def energy(x):
        return field(x,x)+2*x[0]*x[2]-x[3]*x[4]+x[1]-3*x[5]+7*x[1]*x[4]
    levels=[(0,)*8,pi,(-2,1,-1,0,1,0,0,1)]
    tests=cycles=predict=nonzero=0
    for side,ext in product((0,1),words):
        def full(t):
            return (ext+t if side else t+ext)
        def unit(t):
            return (zero+t if side else t+zero)
        def quad(t):
            return field(unit(t),unit(t))
        log=[energy(full(t)) for t in words]
        def scores(x):
            return tuple(log[i]-log[0]-quad(t)+2*field(unit(t),unit(x))
                         for i,t in enumerate(words))
        def record(x,g):
            a=scores(x)
            d=tuple(sum(g[i]*t[k] for i,t in enumerate(words)) for k in range(3))
            cut=tuple(a[i]-2*field(unit(t),unit(d)) for i,t in enumerate(words))
            return energy(full(x))-dot(g,a)+quad(d),cut
        for i,x in enumerate(words):
            a=scores(x)
            for j,t in enumerate(words):
                curv=quad(sub(t,x))
                assert log[j]-log[i]==a[j]-a[i]+curv
                assert curv>=-9
                if a[j]-a[i]>15:
                    assert log[j]-log[i]>6
                    predict+=1
            for g in levels:
                after=list(g)
                after[i]+=1
                e,cut=record(zero,g)
                assert record(x,after)==(e,cut)
                assert record(x,add(g,pi))==record(x,g)
                tests+=1
                cycles+=1
                nonzero+=max(map(abs,cut))<35
    return tests,cycles,predict,nonzero


def masks():
    # Two weak neighbors and one strong, with the last omitted multiplier
    # deliberately much larger than the clipping scale.
    total=0
    for q in (F(1,8),F(1,4),F(1,2)):
        for a,b,c in product((0,1),repeat=3):
            err=miss=0
            for i,j,k in product((0,1),repeat=3):
                prob=q**(i+j+k)*(1-q)**(3-i-j-k)
                actual=F(a,2)-b+10**40*c
                if k:
                    miss+=prob
                    continue
                estimated=(F((1-i)*a,2)-(1-j)*b)/(1-q)+10**40*c
                err+=prob*(estimated-actual)**2
            assert miss==q and err==q*(F(a,4)+b)
            total+=1
    return total


if __name__=='__main__':
    for scale in (1,10,10**40):
        print('transports, cycles, rare, inside cutoff',row_test(scale))
    print('mask variances',masks())
