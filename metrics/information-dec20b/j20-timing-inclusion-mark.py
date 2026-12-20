"""Author diagnostics for the one-sided mark criterion. Natural logarithms."""
from math import log, log1p, exp, isclose
from random import Random


def h(p):
    return -p*log(p)-(1-p)*log1p(-p) if 0 < p < 1 else 0.


def d(q, a):
    return -h(q) - q*log(a) - (1-q)*log1p(-a)


def kl(p, r):
    return sum(x*log(x/y) for x, y in zip(p, r) if x)


def info(p, k):
    out = [sum(x*y for x, y in zip(p, col)) for col in zip(*k)]
    return sum(x*kl(row, out) for x, row in zip(p, k)), out


def tangent(p, k, r):
    q = info(p, k)[1]
    return sum(w*(v-x)*log(x/y) for w, row, alt in zip(p, k, r)
               for x, y, v in zip(row, q, alt) if x)


def rhs(a, ell, cap):
    lam = cap / -log1p(-a)
    logodds = log(a)-log1p(-a)+ell/(a*lam)
    q = 1/(1+exp(-logodds))
    val = lam*log1p(exp(logodds))
    assert isclose(val, cap+q/a*ell-lam*d(q, a), abs_tol=2e-12)
    return val, q


def exclusion(t):
    def cell(i, j):
        if i == j:
            return 0.
        return t[i] if j == (i+1) % 3 else 1-t[i]
    return [[cell(i, j) for j in range(3)] for i in range(3)]


def maximizing(k):
    p = [1/3]*3
    for _ in range(125):
        _, q = info(p, k)
        v = [x*exp(kl(row, q)) for x, row in zip(p, k)]
        p = [x/sum(v) for x in v]
    cap, q = info(p, k)
    assert all(abs(kl(row,q)-cap) < 1e-12 for row in k)
    return p


def modes(delta, doubled):
    k = []
    for group in range(1+int(doubled)):
        for i in range(2):
            for j in range(2):
                w = .5 + (-1)**(i+j)*delta
                lo, hi = 0., .5
                for _ in range(60):
                    mid = (lo+hi)/2
                    if (1-w)*h(mid) < h(.25)/2:
                        lo = mid
                    else:
                        hi = mid
                row = [0.]*(4+4*int(doubled))
                offset = 4*group
                row[offset+i] = w
                row[offset+2+j] = (1-w)*(1-mid)
                row[offset+3-j] = (1-w)*mid
                k.append(row)
    return k


def proper():
    a, rho, eta = .75, .5, .5
    for double in (False, True):
        k = modes(.0001, double)
        common = sum(all(col) for col in zip(*k))
        assert common == (0 if double else 2)
    p = [1/len(k)]*len(k)
    cap, out = info(p, k)
    assert max(out)-min(out) < 1e-12
    assert all(abs(kl(row,out)-cap) < 1e-12 for row in k)
    alt = [[x*(1+eta if i%4 < 2 else 1-eta) for i,x in enumerate(row)]
           for row in modes(0., True)]
    ell = tangent(p, k, alt)
    val, q = rhs(a, ell, cap)
    gap = val - info(p, alt)[0]
    assert gap > .001
    u = info(p, alt)[0] - q/a*(cap+ell)
    v = q/a*h(a)-h(q)
    lam = cap/-log1p(-a)
    assert abs(gap+u+lam*v) < 1e-12
    w = (u/lam - v)/2
    slope = rho*-log1p(-a)/a**2
    for eps in [2.**-i for i in range(12,21)]:
        new_a = a + w/slope*eps
        m = (rho-eps*q)/new_a
        main = [[(rho*x-eps*q*y)/(rho-eps*q) for x, y in zip(row, altrow)]
                for row, altrow in zip(k, alt)]
        assert min(min(r) for r in main) >= 0 and 0 < m < 1-eps
        assert all(abs(m*new_a*z+eps*q*y-rho*x) < 1e-12
                   for j,row in enumerate(k) for x,y,z in zip(row,alt[j],main[j]))
        rev = -m*h(new_a)-eps*h(q)+rho/a*h(a)
        fwd = m*info(p,main)[0]+eps*info(p,alt)[0]-rho/a*cap
        assert rev < 0 and fwd < 0
        assert abs(fwd/eps-u+lam*w) < .0001
        assert abs(rev/eps-v-w) < .0001
    print("Four vs eight rows and 9 compensated perturbations. Test violation", gap)


def controls():
    rng = Random(5428624)
    for _ in range(1024):
        k = exclusion([.5+rng.uniform(-.0001,.0001) for _ in range(3)])
        p = maximizing(k)
        cap, out = info(p,k)
        alt = exclusion([rng.random() for _ in range(3)])
        price, altout = info(p,alt)
        ell = tangent(p,k,alt)
        norm = sum(px*abs(y-x*v/u) for px,row,r in zip(p,k,alt)
                   for x,y,u,v in zip(row,r,out,altout))
        assert abs(ell) <= .03*norm
        assert price-cap-ell >= .5*norm*norm-1e-12
        assert price >= cap*exp(ell/cap)
    count = 0
    for i in range(129):
        x = i/32
        last = -1.
        for j in range(1,101):
            a = j/101/max(1,x)
            current = d(min(x*a,1),a)/-log1p(-a)
            assert current >= last - 1e-12
            last = current
            count += 1
    print("1024 ternary cap perturbations,", count, "scaled divergence values")


if __name__ == '__main__':
    controls()
    proper()
