"""Rational bounds for nonfull masks with large dimension."""
from math import comb,factorial
from fractions import Fraction as F


def m(d):
    return F(1,1-F(1,2**(4-d))) if d<4 else F(32,9)


def constants():
    for d in range(1,9):
        assert m(d)<sum((F(32,100)*d)**i/factorial(i) for i in range(8))
        assert F(55,100)**d*m(d)<=F(63,100)
    assert F(63,100)**3>F(1,4)
    assert 1-F(63,100)-F(32,90)>F(1,100)
    for x,r in [(F(6275,10000),F(63,100)),(F(7,10),F(71,100))]:
        assert x/(1-F(1,2**40))<r
        for d in range(1,9):
            fac=1/(1-F(1,2**(9-d))) if d<=7 else F(32,9)
            assert x**d*fac<=r
    assert (F(8,10)-F(745,1000))*512/3>9
    z=max(comb(l+2,2)*(F(63,100)**l+F(1,2**9)) for l in range(7,20))
    assert z<F(3,2)
    assert comb(22,2)*F(71,100)**20<F(1,4)
    assert F(23,21)*F(71,100)<1
    assert (100*512)**2<2**34
    print("two threshold controls",float(z),F((512*100)**2,2**34))


def average():
    for n in range(1,16):
        for j in range(n+1):
            for d in range(n+1):
                for t in [F(1,2),F(63,100)]:
                    lhs=sum(comb(j,h)*comb(n-j,d-h)*t**h for h in range(min(d,j)+1))/comb(n,d)
                    assert lhs<=(1-(1-t)*j/n)**d
    print("direct hypergeometric controls passed")


if __name__=='__main__':
    constants()
    average()
