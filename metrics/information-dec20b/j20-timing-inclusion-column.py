"""Independent numerical controls for the two posterior contacts. Requires NumPy."""
from math import log, log1p
import numpy as np


def h(x):
    return -x*log(x)-(1-x)*log1p(-x) if 0 < x < 1 else 0.


def active(k):
    # Solve equal row divergences before enforcing a normalized output.
    r = np.sum(k*np.log(k), axis=1)
    v = np.exp(np.linalg.solve(k,r))
    c = log(v.sum())
    q = v/v.sum()
    p = np.linalg.solve(k.T,q)
    assert np.all(p>0)
    scores = np.log(k/q)
    assert np.max(abs(np.sum(k*scores,axis=1)-c)) < 1.e-12
    return p,c,scores


def contacts(k,rho,t):
    p0,c0,l0 = active(k)
    j = np.argmax(p0@l0)
    new = k.copy()
    new[:,j] -= t
    new /= 1-t
    p,c,scores = active(new)
    s = (p@scores)[j]
    assert max(p@scores)==s
    def balance(a):
        b = rho*t/(1-rho*(1-t)/a)
        lam = c/(log1p(-b)-log1p(-a))
        return lam*log(a/b)-((1-a)*c-s)/a, lam, b
    lo, hi = .95, 1-1e-15
    assert balance(lo)[0] > 0 > balance(hi)[0]
    for _ in range(70):
        mid = (lo+hi)/2
        if balance(mid)[0] > 0:
            lo = mid
        else:
            hi = mid
    a = (lo+hi)/2
    dif,lam,b = balance(a)
    assert abs(dif)<1e-7
    m = rho*(1-t)/a
    assert abs(m*a+(1-m)*b-rho)<1.e-13
    assert 0 < b < rho < a < 1
    assert c*rho >= c0*rho and c0 > c*m > c0*rho
    slope = lam*(log1p(-b)-log(b))+s/a
    line = lambda x: -lam*log1p(-b)+x*slope
    assert abs(line(a)-lam*h(a))<1e-7
    assert abs(line(b)-lam*h(b)-b*s/a)<1e-12
    # Test arbitrary output proposals. At each proposal maximize over all
    # row distributions via the log moment formula. Include limiting faces.
    generator = np.random.default_rng(155323)
    n = len(k)
    props = np.vstack((np.eye(n),p@new,generator.dirichlet(.5*np.ones(n),size=512)))
    count = 0
    for x in list(np.linspace(0,1,257))+[a, b]:
        val = lam*h(x) + np.log(props @ np.exp(x/a*scores).T)@p
        assert np.max(val) <= line(x)+1.e-7
        count += len(props)
    return count, (a,b,c*m-rho*c0,h(rho)-m*h(a)-(1-m)*h(b))


def binary():
    count = 0
    for i in range(1,32):
        for j in range(i+1,64-i):
            u,v = i/64,j/64
            k = np.array([[1-u,u],[1-v,v]])
            p,c,L = active(k)
            s = p@L
            assert s[0] > s[1] and c>0
            count += 1
    print("Binary strict score tests",count)


def main():
    binary()
    count = 0
    for k in (np.array([[.8,.2],[.5,.5]]),
              np.array([[.5,.3,.2],[.2,.5,.3],[.3,.15,.55]])):
        for rho in (.25,.5,.75):
            for t in (.0005, .001):
                size,out = contacts(k,rho,t)
                count += size
                if rho==.5 and t==.001:
                    print("dim", len(k), "high, low, excess and price",out)
    print("Proposal checks",count)


if __name__ == "__main__":
    main()
