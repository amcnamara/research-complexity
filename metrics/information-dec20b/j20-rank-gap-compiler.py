"""Exact controls for the geometric mixing signed screen and calibration."""
from fractions import Fraction as F
from itertools import product
from runpy import run_path
from pathlib import Path

repair = run_path(str(Path(__file__).resolve().parents[1] /
                  "information-dec20" / "i20-rank-repair.py"))
mv,compile_signed = (repair[k] for k in ("mv","compile_signed"))
K = 32*3*6**3
one,zero=F(1),F(0)


def swap(y,t):
    return ((F(1,2),y*t/2),(y*t/2,F(1,6)))


def control():
    checks=0
    for t in (one,one-F(1,2**80)):
        for j in range(1,7):
            S=zero
            for w in product((1,-1),repeat=j):
                for k in range(2):  # the third padded coordinate vanishes
                    z=(F(k==0),F(k==1))
                    for y in w:
                        z=mv(swap(y,t),z)
                    S+=sum(map(abs,z))
                    if w==(1,-1,1) and k==0:
                        assert z[0]<0
                        if t==1:
                            assert z[0]==-F(1,12)
                    checks+=1
            assert S<=18
    return checks


def compatible(x,y,n):
    # C0=0, D0=all-half matrix, mu=1/2
    sign=F((x+y)**2,2*(x*x+y*y))
    return F(1,4)<=4*K*K*(1-sign+F(1,n))


def pair(n,t,eps):
    # Difference of the swap models at t and 1, with singleton dummy.
    def block(y):
        a=swap(y,one)
        b=swap(y,t)
        return (tuple(v+(zero,zero,zero) for v in a) +
                tuple((zero,zero)+v+(zero,) for v in b) +
                ((zero,)*5,))
    start=(one,zero,one,zero,one)
    terminal=(32/eps,zero,-32/eps,zero,one)
    letters=[block(y) for y in (1,-1)]
    letters.append(((zero,)*5,)*4+((zero,)*4+(one,),))
    mass=V=zero
    for w in product(range(3),repeat=n):
        z=start
        for y in w:
            z=mv(letters[y],z)
        p=sum(x*y for x,y in zip(z,terminal))
        mass+=p
        V+=abs(p)
    assert mass==1
    _,_,G=compile_signed(start,[letters]*n,terminal,one)
    assert V<=G<=2*V
    distance=(V-1)*eps/32
    assert distance>eps/32 or G<=5
    assert G>5 or distance<=eps/8
    return G<=5


def blend():
    # Concavity in (7), allowing singular weights and rare components.
    checks=0
    for i,j,p in product(range(9),range(9),(0,F(1,2**500),F(1,2),1)):
        a,b=F(i,8),F(j,8)
        assert p*a*a+(1-p)*b*b-(p*a+(1-p)*b)**2==p*(1-p)*(a-b)**2
        checks+=1
    return checks


if __name__=="__main__":
    print("signed action columns",control(),"blends",blend())
    assert compatible(1,0,2**40) and compatible(0,1,2**40)
    assert not compatible(1,1,2**40)
    print("direction screen rejects hidden diagonal",True)
    ans=[pair(3,one-F(1,2**k),F(1,8)) for k in (1,12,80)]
    print("augmented signed pair decisions",ans)
    assert ans==[False,True,True]
