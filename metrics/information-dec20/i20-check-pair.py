"""Word-test lifting, direct pair laws and certified KL endpoints."""
from fractions import Fraction as F
from itertools import product
from functools import cache
from math import isqrt
from random import Random

signs = (-1,1)
indices = (2,3,4)
states = list(product(signs,indices))
out = signs+indices
theta,delta,e = F(1,5),F(3,50),F(6,125)
w = F(1,4)
p = w-theta*delta


def row(x,z,r=p):
    s,i = x
    if z in indices:
        return F(0) if z == i else e/2
    return r if z == -s else 1-r-e


def convert(g):
    scores = {x:sum(row(x,z)*g[z] for z in out) for x in states}
    q = {None:max(F(0),2*max(scores.values())-1)}
    q.update({x:2*b-q[None] for x,b in scores.items()})
    assert min(q.values()) >= 0 and max(q.values()) <= 1
    return q


def tailored():
    # Two successive lifts on nonrectangular events, with intermediate
    # tests taking values strictly between zero and one.
    done = 0
    rng = Random(936)
    seen = set()
    while len(seen) < 97:
        event = frozenset(k for k in product(out,repeat=2) if rng.randrange(2))
        if event in seen or len(event) == len({a for a,b in event})*len({b for a,b in event}):
            continue
        seen.add(event)
        g = {k:F(k in event) for k in product(out,repeat=2)}
        q = {b:convert({a:g[a,b] for a in out}) for b in out}
        h = {y:convert({b:q[b][y] for b in out}) for y in [None]+states}
        for x,z in product(states,repeat=2):
            observed = sum(h[a][b] for a,b in product([None,x],[None,z]))/4
            assert observed == sum(v*row(x,a)*row(z,b) for (a,b),v in g.items())
            done += 1
    return done


@cache
def bounds(x):
    # For y=x^(2^-m), use 1-1/y <= log y <= y-1.
    assert x > 0
    m,scale = 50,2**100
    lo = x.numerator*scale//x.denominator
    hi = -(-x.numerator*scale//x.denominator)
    for _ in range(m):
        lo = isqrt(lo*scale)
        hi = isqrt(hi*scale-1)+1
    return 2**m*F(lo-scale,lo),2**m*F(hi-scale,scale)


def upper_kl(P,Q):
    assert sum(P) == sum(Q) == 1
    return sum(a*bounds(a/b)[1] for a,b in zip(P,Q,strict=True) if a)


def reveal(y,z):
    if z in signs:
        return 1-2*e if z == y[0] else F(0)
    return e if z != y[1] else F(0)


def kernel(y,v,u,a,b):
    # Only observations y and v and the common auxiliary u are read.
    if y and v:
        return reveal(y,a)*reveal(v,b)
    if y:
        return kernel(None,y,u,b,a)
    if a not in signs:
        return F(0)
    if v:
        bias = 2*delta if b in indices else 4*delta*(1-e)/(1-2*e)
        return reveal(v,b)*(F(1,2)+bias*a*u*v[0])
    if b not in signs:
        return F(0)
    c = -8*delta+16*theta*delta**2
    return (1+c*u*a*b)/4


def pair():
    obs = [None]+states
    for y,v,u in product(obs,obs,signs):
        K = [kernel(y,v,u,a,b) for a,b in product(out,repeat=2)]
        assert min(K) >= 0 and sum(K) == 1
    rates = set()
    for x,y in product(states,repeat=2):
        P = {(a,b):row(x,a)*row(y,b) for a,b in product(out,repeat=2)}
        mix = dict.fromkeys(P,F(0))
        info = F(0)
        for u in signs:
            t = u*x[0]*y[0]
            wt = (1+theta*t)/2
            D = {}
            for a,b in P:
                v = sum(kernel(j,k,u,a,b) for j,k in product([None,x],[None,y]))/4
                mix[a,b] += wt*v
                dx = row(x,a,w+delta)-row(x,a,w)
                dy = row(y,b,w+delta)-row(y,b,w)
                assert v == row(x,a,w-t*delta)*row(y,b,w-t*delta)-(1-t*theta)*dx*dy
                D[a,b] = v
            info += wt*upper_kl(D.values(),P.values())
        assert mix == P
        rates.add(info)
    assert len(rates) == 1
    return rates.pop()


def h(t,j):
    return -t*bounds(t)[1-j]-(1-t)*bounds(1-t)[1-j]


def logit(t,j):
    return bounds(t/(1-t))[j]


def q(x):
    return F(1,2)+(w-p)/(2*x)


def slope(x,j):
    return (h(w+x,j)-h(w-x,1-j))/(2*x)


def level(x,j):
    return slope(x,j)+logit(q(x),j)/(4*x)


def stationarity(x,j):
    return ((2*q(x)-1)*level(x,j)+q(x)*logit(w-x,j)
            -(1-q(x))*logit(w+x,1-j))


def single_opt():
    # Enclose any root in this bracket. No floating-point root is used.
    l,r = F(604180808,10**10),F(604180810,10**10)
    assert stationarity(l,0) > 0 and stationarity(r,1) < 0
    assert slope(l,0)+logit(q(r),0)/(4*r) > F(277,100)
    assert slope(r,1)+logit(q(l),1)/(4*l) < F(278,100)
    assert logit(w-r,0)+F(277,100) > 0
    # exp(2.77) > 15. Bound the unrestricted gain when an index is missing.
    term = total = F(1)
    for n in range(1,9):
        term = term*F(277,100)/n
        total += term
    assert total > 15
    assert bounds(F(16,15))[1]-h(w,0)+F(278,100)*w < bounds(F(3,2))[0]/2
    lo,hi = bounds(F(2))
    lower = ((lo-h(q(r),1))/2+h(p,0)-q(l)*h(w-l,1)-(1-q(r))*h(w+r,1))/hi
    upper = ((hi-h(q(l),0))/2+h(p,1)-q(r)*h(w-r,0)-(1-q(l))*h(w+l,0))/lo
    assert F(2806812,10**8) < lower < upper < F(2806813,10**8)
    print("optimal single sum interval, bits",float(lower),float(upper))


def compare():
    x = states[0]
    lower = F(8,5)*(w-p) - upper_kl([row(x,z) for z in out],
                                     [row(x,z,w) for z in out])
    aux = upper_kl([(1+theta*t)/2 for t in signs],[F(1,2)]*2)
    upper = (F(3,4)*aux+pair())/2
    lo,hi = bounds(F(2))
    assert lower > F(18805,10**6) and lower > hi*F(271,10000)
    assert upper < F(17195,10**6) and upper < lo*F(249,10000)
    print("single lower and pair upper, bits",float(lower/hi),float(upper/lo))
    print("kernel rows",98,"conditional entries",1800,"product cells",900)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    single_opt()
    compare()
    print("two-stage event rows",tailored())
