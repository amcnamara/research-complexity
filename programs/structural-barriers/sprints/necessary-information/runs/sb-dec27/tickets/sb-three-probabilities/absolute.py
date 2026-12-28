"""Arithmetic checks on the three mean intervals and the two changes of mask law."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb,factorial
from discount import pair, s


def constants():
    n=100000
    assert sum(F(127,100)**j/factorial(j) for j in range(15))>F(32,9)
    assert max(F(1,6)+F(1,94),F(1,96)+F(1,4))*F(127,100)<F(1,3)
    assert 3*F(64,63)**2<4
    for u in [F(1,8),F(49,50)]:
        assert (1-u)*(u/(2-u))**2/8>F(1,2100)
    assert 576*n*n<2**(n//2100)  # e>2
    assert F(3,4)**4*2<F(2,3)
    assert 576*n**3<(F(3,2)**1000)
    assert F(63,100)**3>F(1,4)
    assert all(comb(b,2)*F(63,100)**(b-2)/4<1 for b in range(3,8))
    assert F(7,5)*F(63,100)<1
    # At 1/25, exp(-x) is at least 1-x.
    assert 2**4*(1-F(49,51)**2/2)**5<F(24,25)**5
    assert 576*n**2*100<2**(n//25)
    assert comb(9,2)*F(63,100)**7<F(142,100)
    assert comb(21,2)*100<2**(n//60) and (100*n)**2*100<2**(n//15)
    print("threshold arithmetic passed")


def mask(n,k,p):
    z=[comb(n,m)*p**m*(1-p)**(n-m)*s(m,k) if m<n else F(0) for m in range(n+1)]
    def check(w):
        q=[t/sum(w) for t in w]
        u=sum(m*t for m,t in enumerate(q))/n
        for j in range(n+1):
            assert sum(comb(m,j)*t for m,t in enumerate(q))<=comb(n,j)*u**j
            assert sum(comb(n-m,j)*t for m,t in enumerate(q))<=comb(n,j)*(1-u)**j
        return u
    u=check(z)
    v=check([t/2**m for m,t in enumerate(z)])
    assert v>=u/(2-u)
    return u,v


def estimates():
    cnt=0
    for k in range(6,12):
        for a,b in combinations_with_replacement(range(k,14),2):
            for j in range(a+1):
                x=F(((1<<k)-1)*((1<<j)-1),1<<(a+b))
                assert x<=pair(a,b,k,j)<=4*x
                cnt+=1
    print("two-sided pair estimates",cnt)
    for n,k in [(13,6),(19,13),(40,6),(45,39)]:
        for p in (F(1,200),F(1,8),F(2,3),F(99,100)):
            mask(n,k,p)
    print("inclusions, omissions and count tilts passed")


if __name__=="__main__":
    constants()
    estimates()
