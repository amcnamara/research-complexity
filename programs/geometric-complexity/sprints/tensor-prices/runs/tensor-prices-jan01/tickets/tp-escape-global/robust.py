"""Exact margin checks at large dimensions for open.md and scalar.md."""
from fractions import Fraction as F
from math import ceil, comb, floor


def check(j, bump):
    # Exact cubes, their successors and one longer non-cubic progression.
    r = j**3 + bump
    l = 20*j*j + (0 if bump == 0 else 1 if bump == 1 else 14)
    assert (l-1)**3 < 8000*r*r <= l**3
    k = 3*r
    h = 4*(r-l)//3
    n = k-h
    p = F(l, n)
    v = F(r-l, h)
    e = F(1, 100*k)
    b = p*F(l-1, n-1)
    assert F(3, 4) <= v < F(7, 8) and p < F(1, 48)
    assert v*(1-e) > F(1, 2) > p+e
    assert 3*v*(1-e) >= 2
    assert p*(1-2*v) + 3*e < 0
    a_h = v*(1-2*F(r-l-1, h-1))
    assert a_h <= -v/3 and a_h+3*e < 0
    assert (1-e)/8 > k*e and l*p*p >= F(8000, 9)
    upper = ceil(1/(3*p))
    assert (v+upper*p)*(1-e) >= 1
    assert F(upper*(l+1), n) <= F(35, 100)
    assert F(13, 10)*p < F(1, 20)
    assert F(13, 10)*F(35, 100) < F(48, 100)
    assert 21**2 < 4*130 and 136**2 < 4*4800
    # In each case charge the full absolute perturbation on every test.
    f, a = 1-2*p+b, p-2*b
    assert a > 0 and f > 0
    for short in (False, True):
        delta = e if short else F(1, k**3)
        m = floor(1/p-p) if short else floor(1/p)-1
        assert 6 < m < n
        budget = (2*m+1 if short else 2*k+1)*delta
        assert budget < (1-m*p)/8
        for t in ((1, 3) if short else (6,)):
            alpha = F(m-t, n-t)
            avg = (1-alpha*(l-1))/(1-alpha)
            mid = ((1+p+t)*l+m)/(n-m) if short else F(8*l+m, n-m)
            assert avg <= mid <= (t+(F(105, 100) if short else F(21, 10)))*p
        s = ceil(200/p) if short else l//2
        d = floor(s*f/a)-1
        assert 1 <= s <= k and 1 <= d <= n-2
        assert 3*(s+d)*delta < p/10 < a <= s*f-d*a
        x = F(d, s*(n-2))
        u = f/(a*(n-2))
        assert 0 < 1-2*u and 0 < u-x < F(2, s*(n-2))
        g = lambda z: (l*z-1)/(1-2*z)
        assert g(u) == b/(1-2*p)
        assert g(u)-g(x) == (l-2)*(u-x)/((1-2*u)*(1-2*x))
        if short:
            assert g(u)-g(x) <= F(11, 1000)*p*p
        loss = 3*x/(1-2*x)
        assert loss <= F(6, l)
        cap = F(405, 100) if short else F(81, 10)
        assert g(x)*(1-cap*p)-loss >= F(96, 100)*p*p
    # Use an upper bound on the sampled interval's mandatory size.
    u = j//1000
    assert u*p <= F(1, 16)
    count = 1+u+comb(u, 2)
    charged = k*(1+u)*e
    tol = F(2*k*3*comb(r, 2), 8*r*(r-1)*(k+1)**2)
    assert 1-p-e > F(3, 4) > tol
    assert F(13*l, 16)-charged-tol > F(l, 2)*(1+F(1, 512)+count*e)
    assert 7*n*24 >= 35*r*8


if __name__ == "__main__":
    total = 0
    for j in [*range(20000, 21000), 10**6, 10**9, 10**15]:
        for bump in [0, 1, j]:
            check(j, bump)
            total += 1
    print("dimensions with both schedules and local lower margins", total)
