"""Exact finite certificates for the moved cells of the slice proof."""
from itertools import product
from fractions import Fraction as F
from math import floor

words=list(product((0,1),repeat=3))
even=[t for t in words if sum(t)%2==0]
odd=[t for t in words if sum(t)%2]
parts=[
    ((1,2,4,8,16,32,64,128,256),42),
    ((-1,2,1,3,4,-5,-2,2,0),3),
    ((3,1,-2,1,-1,0,1,2,2),1),
]
def y(j,x):
    (v,a)=parts[j]
    return sum(i*t for i,t in zip(v,x))-a

def energy(j,x):
    return ((j+1)*x[0]*x[2]+x[1]*x[2]-x[0]
            +x[0]*x[4]-2*x[2]*x[5]+x[0]*x[6]-x[2]*x[7]+x[1]*x[8])

def shift(j,t,pins):
    z=(0,)*3+pins+(0,)*3
    v=t+z[3:]
    return (y(j,v)-y(j,z),energy(j,v)-energy(j,z))

def plus(u,v):
    return tuple(i+j for i,j in zip(u,v))

def minus(u,v):
    return tuple(i-j for i,j in zip(u,v))

def test():
    checks=bad=active=cycles=0
    den=17
    zero=(0,)*3
    for j in range(len(parts)):
        assert any(y(j,x)==0 for x in product((0,1),repeat=9))
        for pins in words:
            d={t:shift(j,t,pins) for t in words}
            def potential(z):
                a,c=z
                return 4*a*c+a**3-c*c
            for g in product(range(-4,5),repeat=2):
                z=g
                diff=0
                for a,b in zip(even,odd):
                    u=minus(z,d[b])
                    diff+=potential(plus(u,d[a]))-potential(plus(u,d[b]))
                    z=plus(u,d[a])
                assert z==g and diff==0
                cycles+=1
            for hidden,t in product(words,repeat=2):
                x=zero+pins+hidden
                v=t+x[3:]
                a,c=d[t]
                unpinned=abs(energy(j,v)-energy(j,x)-c)
                assert unpinned<=3
                for base in (0,y(j,x),1):
                    ok=y(j,x)==base
                    assert ok==(y(j,v)==base+a)
                    active+=ok
                    errors=0
                    for off in range(den):
                        k=floor(F(energy(j,x)-base+off,den))
                        h=floor(F(energy(j,v)-base-c+off,den))
                        errors+=k!=h
                        checks+=1
                    assert errors==unpinned
                    bad+=errors
    assert 0<bad<checks and 0<active<checks//den
    print("bins",checks,"crossings",bad,"true predicates",active,"cycles",cycles)

if __name__=="__main__":
    test()
