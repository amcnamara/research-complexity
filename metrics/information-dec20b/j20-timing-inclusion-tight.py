"""Relative reverse discount tests and a dependent tight-face boundary."""
from math import log, log1p, fsum
from fractions import Fraction as Q
from random import Random


def d(x,y):
    if x == 0:
        return y
    a = (x-y)/y
    return x*log1p(a)-x+y if abs(a)<.25 else x*log(x/y)-x+y


def profile(p, r, q):
    t = sum((a-b)**2/(2*(a+b)) for a,b in zip(*p) if a+b)
    if q == r:
        g = r*(1-r)*sum((a-b)**2/((1-r)*a+r*b) for a,b in zip(*p) if a+b)
    else:
        val = fsum(d((1-q)*a+q*b,(1-r)*a+r*b) for a,b in zip(*p) if a+b)
        g = val/(d(q,r)+d(1-q,1-r))
    assert r*(1-r)*t-5.e-12 <= g <= 2*t+5.e-12
    return t,g


def paired(a, d):
    return ((a,1-a,0.),(a*(1-d), (1-a)*(1-d),d))


def mix(p,q):
    return tuple(tuple((x+y)/2 for x,y in zip(a,b)) for a,b in zip(p,q))


def cells():
    count = 0
    rng = Random(706)
    for i in range(1,20):
        s = 2.**-i
        # Permuting rare cells can make a hull point much less informative.
        a, b = paired(rng.random(),s)
        pairs = [((1-s,s,0.), (1-s,0.,s)), (a,b)]
        for p in pairs:
            u = p[::-1]
            for r in (.125,.5,.75):
                for q in (0.,.25,.5,.75,1.,r):
                    t,g = profile(p,r,q)
                    _,f = profile(u,r,q)
                    th,h = profile(mix(p,u),r,q)
                    assert th == 0 and h <= (g+f)/2+1.e-12 and t>0
                    if p == pairs[0]:
                        assert abs(g-f) < 1.e-12
                    count += 1
    return count


def geometry():
    K = [(Q(a,2),Q(b,2),Q(c,2),Q(d,2)) for a,b,c,d in
         ((1,1,0,0),(0,0,1,1),(1,0,1,0),(0,1,0,1))]
    def image(v):
        return tuple(sum(a*b for a,b in zip(v,row)) for row in zip(*K))
    assert image((1,1,-1,-1)) == (0,0,0,0)
    assert image((Q(1,2),Q(1,2),0,0)) == (Q(1,4),)*4
    count = 0
    for a in range(-24,25):
        for b in range(-24,25):
            v = (a,b,-a-b,0)
            assert sum(x*x for x in v)<=6*sum(x*x for x in image(v))
            count += 1
    return count


def scales():
    count = 0
    for m in (Q(1),Q(3,2),Q(2)):
        for j in range(1,61):
            delta = Q(1,2**(2*j))
            R = Q(1,2**int(2*j*m))
            V = Q(1,2**int(2*j*(2-m)))
            assert V*R == delta**2
            for i in range(10,80,2):
                x = Q(1,2**i)
                # L=8 and k0=1/64. Reach the inner ball from LV.
                assert 8*V*x**5 <= V*x**4/64
                count += 1
    return count


if __name__ == '__main__':
    print('convex hull checks', cells())
    print('tight row checks', geometry())
    print('power identities', scales())
