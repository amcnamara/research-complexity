"""Exact Bernoulli transfer, three-level posterior and product-tail checks."""
from fractions import Fraction as F
from math import comb, factorial


def tail(n,k,p):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))


def exp_bound(x):
    assert 0<x<1
    return (sum(x**j/factorial(j) for j in range(11))
            +x**11/factorial(11)/(1-x/12))


def small_batch():
    R=F(1161,1000)
    assert exp_bound(F(13,20))<F(33,20)*R
    assert sum(F(11,10)**j/factorial(j) for j in range(6))>3
    n=17
    def new(p):
        return p/(p+(1-p)*R)
    results=[]
    for j in range(1,n+1):
        lo,hi=F(0),F(1)
        for _ in range(32):
            u=(lo+hi)/2
            if (u+(1-u)*R)**(n+1)>R**(n-j+1):
                lo=u
            else:
                hi=u
        results.append(tail(n,j,hi)-tail(n,j,new(lo)))
    print("upper",n,float(max(results)))
    assert max(results)<F(1249,10000)


def larger_batch():
    a,b=F(501,1000),F(1499,1000)
    u=(3*a+5*b)/8
    assert u==F(4499,4000)
    assert 5*a+8*u+3*b==16
    # e^(-D(5/8||3/8))=(3/5)^(1/4)
    assert (F(4681,5319))**4<F(3,5)
    # Score perturbation < 10^-9 before log likelihood slack.
    assert (F(5319,10000)+F(1,10**9))*exp_bound(F(2,10**5))<F(532,1000)
    r=F(532,1000)
    w=tail(27,15,u/2)-tail(27,15,r)
    print("lower",27,float(w))
    assert w>F(126,1000)
    for h in range(27):
        for k in range(1,h+2):
            assert tail(h+1,k,r)==(1-r)*tail(h,k,r)+r*tail(h,k-1,r)
    print("recursions",sum(range(1,28)))


if __name__=="__main__":
    small_batch()
    larger_batch()
