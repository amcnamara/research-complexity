"""Diagnostics for the independent saddle and compensated activation."""
from math import exp, log, log1p
from random import Random


def h(t):
    assert -1e-12 <= t <= 1+1e-12
    return -t*log(t) - (1-t)*log1p(-t) if 0 < t < 1 else 0.


def phi(p,z,M):
    return h(p*z) - p*h(z) + p*z*M


def cap(z,M):
    p = min(1.,1/(z*(1+exp(h(z)/z-M))))
    return phi(p,z,M)


def value(rho,e,M,f,z):
    m = f/cap(z,M)
    request = e/z
    off = (m-rho*request)/(1-rho)
    if off < -1e-14:
        return float("inf")
    return h(m)-rho*h(request)-(1-rho)*h(off)


def incidence():
    rng = Random(143765)
    # Edges of triangle plus disjoint square. Nonblank outputs are vertices.
    edges = [(0,1),(1,2),(2,0),(3,4),(4,5),(5,6),(6,3)]
    M = log(7/2)
    def info(rows,p):
        prior = [p/7]*7+[1-p]
        output = [sum(a*b for a,b in zip(prior,v)) for v in zip(*rows)]
        return sum(a*x*log(x/y) for a,row in zip(prior,rows) if a
                   for x,y in zip(row,output) if x)
    for i in range(1024):
        p = rng.random()
        rows = []
        total = 0
        for u,v in edges:
            z = .25 if i == 0 else rng.random()
            s = .5 if i == 0 else rng.random()
            row = [0.]*7+[1-z]
            row[u],row[v] = z*s,z*(1-s)
            rows.append(row)
            total += z
        rows.append([0.]*7+[1.])
        excess = info(rows,p)-phi(p,total/7,M)
        assert excess >= -1e-12
        if i == 0:
            assert abs(excess)<1e-12
    print("1024 support bounds, including equality on the graph")


def dual():
    outcomes = 0
    curvature = 0
    for p in (.05,.25,.375,.5,.7,.95):
        for M in (0.,.1,log(2),log(7/2),5.):
            for k in (.5,1,2,4,8,12):
                prev = float("inf")
                for j in range(1,65):
                    q = j/65
                    R = exp(k*q-M)
                    if R > 1/p:
                        cur = (1-p)*k*k*R*q*(1-q)/(R-1)**2
                        assert cur < prev
                        prev = cur
                        curvature += 1
                        z = (R-1/p)/(R-1)
                    else:
                        z = 0.
                    score = k*p*q*z-phi(p,z,M)
                    for i in range(33):
                        assert score >= k*p*q*i/32-phi(p,i/32,M)-1e-12
                        outcomes += 1
    print(curvature,"positive branch curvature checks,", outcomes,"dual comparisons")


def budgets():
    controls = 0
    for rho in (.25,.5,.75):
        for e in (.1,.5,.9):
            for M in (0.,log(2),log(7/2)):
                for a in (.25,.5,.75):
                    f = (rho+(1-rho)*a)*cap(e,M)
                    mark = value(rho,e,M,f,e)
                    best,z = min((value(rho,e,M,f,v),v)
                                 for v in (e+(1-e)*j/2048 for j in range(2049)))
                    assert best <= mark
                    assert 0 < best <= h(rho)+1e-12
                    if rho==e==a==.5:
                        print("rho=e=.5, midpoint f, M", M,
                              "cover", mark, "best grid",best,"at",z)
                        assert best < mark and z > e
                    controls += 1
    print(controls,"budgets and 2049 candidate reveals per budget")


if __name__ == '__main__':
    incidence()
    dual()
    budgets()
