"""Exact small cases for the pilot, independent batches and selection."""
from fractions import Fraction as F
from itertools import product
from math import prod


def avg(xs):
    return sum(xs, F(0))/len(xs)


def sign(a,b):
    return (-1)**(a&b).bit_count()


def degree(a):
    return sum(int((a>>j)&3 != 0) for j in range(0,6,2))


def spectrum():
    D=64
    f=[1+(F(1,2) if i%2 else -F(1,2))*sign(i,19) for i in range(D)]
    # Use a second character and a bounded linear combination.
    f=[(z+1+F(1,2)*sign(i,21))/2 for i,z in enumerate(f)]
    g=f[:]
    for j in (0,2,4):
        g=[F(3,4)*z+F(1,4)*avg([g[i^(t<<j)] for t in range(4)])
           for i,z in enumerate(g)]
    rho=F(3,4)**2
    diff=[u-v/rho for u,v in zip(f,g)]
    for a in range(D):
        lam=F(3,4)**degree(a)
        hat=lambda h: avg([z*sign(i,a) for i,z in enumerate(h)])
        assert hat(g)==lam*hat(f)
        assert hat(diff)==hat(g)*(1/lam-1/rho)
    assert avg(f)==avg(g)==1
    assert any(x for x in diff)
    return D


def batches(g,K,M):
    D=len(g)
    c=F(1,K)
    offsets=[F(1,2)+F(i,2*D) for i in range(D)]
    means=[(a+c*b)**K for a,b in zip(offsets,g)]
    Z=avg(means)
    mass=[0]*D
    selected=[0]*D
    err=var=0
    records=0
    cross=[[0]*D for _ in g]
    for data in product(range(D),repeat=K*M):
        prob=prod(g[i]/D for i in data)
        w=[prod(a+c*F(D,M)*data[h*M:(h+1)*M].count(i) for h in range(K))
           for i,a in enumerate(offsets)]
        records+=1
        norm=avg(w)
        err+=prob*abs(norm-Z)
        var+=prob*(norm-Z)**2
        for i in range(D):
            mass[i]+=prob*w[i]
            selected[i]+=prob*w[i]/(norm*D)
            for j in range(D):
                cross[i][j]+=prob*w[i]*w[j]
    assert mass==means and sum(selected)==1
    assert all(cross[i][j] <= means[i]*means[j]
               for i in range(D) for j in range(D) if i!=j)
    assert var<=sum(cross[i][i] for i in range(D))/D**2
    gap=sum(abs(q-x/(D*Z)) for q,x in zip(selected,means))/2
    assert 0<gap<=err/(2*Z) and err**2<=var
    return records


def powers():
    for k in (1,2,5,19,128):
        for j in range(101):
            f=F(50+j,100)
            w=(1+(f-1)/k)**k
            assert f<=w<=F(11,9)*f
    for r in range(1,41):
        a=F(1,200)
        gap=((1+a)**r-(1-a)**r)/((1+a)**r+(1-a)**r)
        assert gap<=r*a
    assert (1+F(1,20))**100>100
    assert F(92,100)*41-F(95,100)*40<0


if __name__=="__main__":
    print("spectrum",spectrum())
    print("ordered records",sum(batches(g,k,m) for g in
          ([F(1,2),F(1),F(3,2)],[F(3,4),F(5,4)])
          for k,m in [(2,1),(2,2),(3,2)]))
    powers()
