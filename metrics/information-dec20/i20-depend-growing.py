"""Exact checks for the stopped-sweep powers and a zero-cost large menu."""
from fractions import Fraction as F
from itertools import product
from math import prod


def budget():
    # Exponents of r in A, the inflated second moment and order error.
    cap = F(1,64)
    moment = F(1,512)
    assert 2*cap<1 and cap<F(1,31)
    assert 2*F(1,8192)**2 < moment < cap/2
    assert F(2,16)*(cap/10)**2 * 8192**2 >= 8
    trials = 0
    for k in range(3,67):
        n = 2**k
        z = 64*k
        r = (2*n)**31 * z**5
        assert r < 2**z
        # Suppress fixed prefactors. Duplicating a shared bad event n
        # times in the component sum has exactly this worst-case cost.
        t2 = F(z,r)
        delta = F(1,n**15*z**2)
        rho2 = t2/delta**2
        assert n*rho2 == F(1,2**31)
        assert n**64 >= r
        assert r*t2==z
        assert n**14*z**2*delta == F(1,n)
        trials += 1
    return trials


def component(x,e):
    a,b,c = x
    return (1+F(e*a,2))*(1+F(e*b*c,2))/8


def target(x):
    return (1+F(prod(x),4))/8


def controls():
    bits = (-1,1)
    table = list(product(bits,repeat=3))
    assert min(map(target,table)) == F(3,32)
    assert (F(5,3))**4 > F(25,16)
    for e in bits:
        assert sum(component(x,e) for x in table)==1
        assert min(component(x,e) for x in table)>0
    trials = 0
    for r in range(1,5):
        moment = 0
        for x in product(table,repeat=r):
            p = prod(map(target,x))
            q = sum(prod(component(a,s) for a,s in zip(x,e))
                    for e in product(bits,repeat=r))/2**r
            assert p==q
            moment += p*p/q
            trials += 1
        assert moment==1
    return trials


if __name__=='__main__':
    print(budget(),"dyadic budgets and",controls(),"exact large-menu rows")
