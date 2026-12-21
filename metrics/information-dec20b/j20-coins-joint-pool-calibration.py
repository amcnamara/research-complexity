"""Finite controls for the joint three-duration filter, assertions enabled."""
from fractions import Fraction as F
from itertools import product
from math import asin, exp, expm1, fsum, log1p, prod, sqrt


def thin(probs):
    law = [F(1)]
    for p in probs:
        left = [x*(1-p) for x in law] + [F(0)]
        right = [F(0)] + [x*p for x in law]
        law = [a+b for a,b in zip(left,right)]
    return law


def discrete():
    tests = 0
    for qs in product((F(0), F(1, 7), F(3, 8), F(1)), repeat=4):
        target = thin([p/2 for p in qs])
        source = thin(qs)
        sim = [F(0)]*5
        for m, p in enumerate(source):
            for k, r in enumerate(thin([F(1, 2)]*m)):
                sim[k] += p*r
        assert target == sim
        tests += 1
    mask_tests = 0
    for rows in product(((F(1, 7), F(1, 3), F(1, 2)),
                         (F(1, 6), F(1, 2), F(3, 8)), (F(0),)*3), repeat=3):
        for i,j,k in ((1,2,1), (1,1,2), (0,0,1), (1,0,2)):
            m, L = 3, 2
            a = F(1, L*m)
            total = 0
            for mask in product((0,1), repeat=3):
                pr = a**sum(mask)*(1-a)**(3-sum(mask))
                zero = [prod(1-row[r]*b for row,b in zip(rows,mask)) for r in range(3)]
                total += pr * zero[0]**(i*m)*zero[1]**(j*m)*zero[2]**k
            assert total == prod(1-a+a*(1-u)**(i*m)*(1-v)**(j*m)*(1-w)**k
                                 for u,v,w in rows)
            mask_tests += 1
    return tests, mask_tests


def c(d, g):
    return 2/g*(d+expm1(-d*g)/g)


def w(x, g, e, delta):
    return 1+e*expm1(-4*delta*x/g)/2


def q(t, g, p, e):
    a = 4*asin(sqrt(p))**2
    r = 2*a/(g+sqrt(g*g-4*a))
    return -e*(expm1(-r*t)+r/(g-2*r)*(exp(-r*t)-exp(-(g-r)*t)))/2


def numerical():
    pairs = 0
    for g in (1, 1.1, 1.5, 1.875, 2):
        for delta in (0.1, 1/128, 1/8192):
            for x in (0.75, 1, 1.25):
                for d in (1,2):
                    assert exp(-c(d,g)*(0.75*x)) == exp(-c(d,g)*(0.5*1.5*x))
                assert w(x,g,0.75,delta) < w(1.5*x,g,0.5,delta)
                pairs += 1

    tests = 0
    for n in (10**8, 10**10, 10**12):
        cap = round(sqrt(n))
        groups = [(cap//2, 1/cap, 1, 0.75), (n//4, 1/n, 2, 0.5)]
        groups += [(n//100, 5/n, 1.04+0.2*i, 0.51+0.05*i) for i in range(5)]
        assert fsum(N*p for N,p,_,_ in groups) == 1
        for delta in (0.1, 1/8192):
            for s in (cap+0.35, n/16, n/(2*delta)):
                m,T = round(s), round(s*delta)
                assert 1 <= T <= n
                for L in (2, 19, 100):
                    for i,j,k in ((L,1,L), (0,0,L), (1,L,1), (L,L,0)):
                        logs, terms = [], []
                        for N,p,g,e in groups:
                            assert abs(1-q(T,g,p,e)-w(s*p,g,e,delta)) < 15*p
                            logzero = fsum(r*log1p(-q(t,g,p,e)) for r,t in
                                           ((i*m,1),(j*m,2),(k,T)))
                            logs.append(N*log1p(expm1(logzero)/(L*m)))
                            expo = -e*s*p*(i*c(1,g)+j*c(2,g))+k*log1p(w(s*p,g,e,delta)-1)
                            terms.append(-N*expm1(expo)/s)
                        assert -20 <= fsum(logs) <= 0
                        assert abs(-L*fsum(logs)-fsum(terms)) <= 40*L/sqrt(n)
                        tests += 1
    return pairs, tests


if __name__ == "__main__":
    print("thinning, masks", discrete(), "alias pairs, mixed transforms", numerical())
