"""Exact likelihood controls. Run python3.13 -B from the checkout root."""
from fractions import Fraction as F
from math import comb


def test(n, eta, s):
    q, d = eta/s, F(20,s*n)
    u = 1-eta+4*q
    if eta == F(100,n) and s == 4:
        assert q == F(25,n) and q+2*d+d*d/q == F(36,n)
    p = [F(0), d/(1-eta), (2*d+d*d/q)/(1-eta)]
    rates = [q + (1-eta)*z for z in p]
    assert rates[0]*rates[2] == rates[1]**2
    m = int(n*n*eta/2000)
    assert m >= 1
    checked = 0
    for hits in range(m+1):
        for odd in (range(m-hits+1) if s == 8 else [0]):
            a,b,c = [z**hits * ((u-z)/3)**(m-hits-odd)*q**odd for z in rates]
            assert 5*a*c >= 4*b*b
            assert 4*b/(15*a+4*b+c) <= F(3,8)
            checked += 1
    mean = (4*p[1]+p[2])/20
    gap = (1-(1-mean)**n)*(4*p[1]/(20*mean)-F(3,8))
    assert gap > F(1,8)
    change = (1-eta)*F(4,n)
    assert change**2*(1/q+1/(u-q)) <= 256/(n*n*eta)
    return checked


def root_check(n, eta, p, m):
    # Compute the exact first and second absolute moments of the
    # empirical inverse error after clipping, before normalization.
    q = eta/4
    z = q+(1-eta)*p
    l1 = l2 = F(0)
    for k in range(m+1):
        prob = comb(m,k)*z**k*(1-z)**(m-k)
        diff = max(0,(F(k,m)-q)/(1-eta))-p
        l1 += prob*abs(diff)
        l2 += prob*diff**2
    assert l1*l1 <= l2 <= z*(1-z)/(m*(1-eta)**2)
    if p >= q:
        assert l2/p <= F(8,m)
    else:
        assert l1*l1 <= 2*eta/m


if __name__ == "__main__":
    total = roots = 0
    for n in (200, 256, 500, 800):
        for eta in sorted({F(100,n), F(1,2)}):
            for s in (4,8):
                total += test(n, eta, s)
            for p in [0,eta/8,eta/4,F(1,2),1]:
                for m in (1,9,30):
                    root_check(n, eta, p, m)
                    roots += 1
    print(total, "likelihood cases,", roots, "root controls")
