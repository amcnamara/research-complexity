"""Controls for public list thinning and the aligned terminal-label experiment."""
from fractions import Fraction as F
from itertools import product
from math import ceil, cos, exp, floor, isclose, log, pi, sin


def grid():
    # Numerical diagnostics of the real-valued raised cosine kernel.
    n = 0
    for L in (4,7,12,37,512):
        for j in range(-128,129):
            # Include cases where a moving endpoint is an integer.
            x = j/32
            w = exp(x)
            m = 16*exp(L/2)
            a = sq = fisher = mass = count = var = 0.
            for k in range(ceil(x-L/2),floor(x+L/2)+1):
                t = pi*(k-x)/L
                phi = 2*cos(t)**2/L
                grad = -4*pi*sin(t)*cos(t)/L**2
                lam = m*exp(k)
                u = w*phi/lam
                assert 0 <= u <= 1/16 + 1e-12
                count += lam
                mass += u*lam
                sq += u*u*lam
                a += grad
                if abs(t) < pi/2-1e-11:
                    fisher += (phi-grad)**2/phi
                f = lam-floor(lam)
                var += f*(1-f)*u*u
            assert isclose(mass,w,rel_tol=1e-10)
            assert abs(a)<1e-10
            assert fisher <= 1+(2*pi/L)**2+1e-10
            assert count <= 2*m*w*exp(L/2)*(1+1e-10)
            assert var <= sq+1e-10 and sq <= w/16+1e-10
            n += 1
    return n


def races():
    # Same public exponential clocks, arbitrary ties between supports.
    choices = [p for p in product(range(4),repeat=3) if sum(p)==3]
    n = sharp = 0
    for a,b in product(choices,repeat=2):
        p,q = [F(x,3) for x in a],[F(x,3) for x in b]
        t = sum(abs(u-v) for u,v in zip(p,q))/2
        agree = sum(1/sum(max(u/x,v/y) for u,v in zip(p,q))
                    for x,y in zip(p,q) if x*y)
        assert t <= 1-agree <= 2*t/(1+t)
        sharp += 1-agree==2*t/(1+t)
        n += 1
    return n,sharp


def combine():
    # Exact derivative energies for every pair of binary transitions
    # below a binary root, with signed derivatives adding to zero.
    n = 0
    for p,q,r in product(map(lambda i:F(i,8),range(1,8)),repeat=3):
        for s,t,u in product((-1,1),repeat=3):
            info = F(0)
            for a,b,c,d in ((p,s,q,t),(1-p,-s,r,u)):
                for e,f in ((c,d),(1-c,-d)):
                    info += (b*e+a*f)**2/(a*e)
            assert info == s*s/(p*(1-p))+p*t*t/(q*(1-q))+(1-p)*u*u/(r*(1-r))
            n += 1
    return n


def blocks():
    # Exact finite control of the sign-score marginal before concentration.
    for h in range(1,10):
        # h positions, symmetric signs r and P(bit=1|r)=1/2+r/4.
        fixed = hit = F(0)
        for signs in product((-1,1),repeat=h):
            fav = sum(signs)
            fixed += F(int(fav>=h/4),2**h)
            hit += F(int(fav>=h/4)*3**signs.count(1),4**h)
        assert fixed <= exp(-h/32)
        assert 1-hit <= exp(-h/32)
    return h


if __name__=="__main__":
    print("numeric grid",grid())
    print("races and tight upper bounds",races())
    print("exact derivative trees",combine())
    print("block controls",blocks())
