"""Checks for prefix_price.md. Run with python3 -B prefix_price.py."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F


def signs():
    theta = F(1, 1000)
    delta = F(1, 100000)
    L = F(3000, 3499)
    b = F(1, 6) - theta/3
    x = 1 - 1/(2*(1-b))
    a, c = 1 - 1/(3*x), theta/x
    assert x == F(1001, 2501) and c == F(2501, 1001000)
    assert (1+a-c/3)*L == (1+b)*L == 1
    assert (1-a)*x == (1-x)*(1-b)*F(2, 3) == F(1, 3)
    p, q = F(58, 1000), F(61, 1000)
    assert 3*p*(1-p) < a-c < 3*q*(1-q)
    assert c < F(1, 400) < 3*p*p/4
    # ln 2 = 2 atanh(1/3), with the remaining series bounded geometrically.
    z = F(1, 3)
    low = 2*(z+z**3/3)
    high = low + 2*z**5/(5*(1-z*z))
    assert F(69, 100) < low < high < F(7, 10)
    assert 11**3499 * 2**3000 < 20**3499
    E_upper = 1-1/(2*F('0.70')) + F(5, 3)*(
        (1+F(1, 400))*(F(20, 11)-1)/(2*F('0.69')) - F('0.85'))
    slope = (1+theta)*delta/(6*x*x*(1-b)**2)
    assert E_upper < -F(1, 10)
    assert slope < 2*delta and (1+b)/2 < L < 1
    assert slope*L + (1+a-c/3)*delta/2 < 3*delta < c/10
    print("Derivative upper bounds for A and B", 3*delta-c/10, delta*((1+b)/2-L))


def fields(r):
    theta, delta = D('0.001'), D('0.00001')
    b = D(499)/3000 - delta*r
    x = 1-1/(2*(1-b))
    a, c = 1-1/(3*x), theta/x
    L = D(3000)/3499 + delta*r/2
    ln2 = D(2).ln()
    d = (-ln2*L).exp()
    g = r/2
    rho = g+(r-g)*c
    s = (((d-rho)/(1-rho)).ln()/3).exp()
    J = -s.ln()/ln2
    K = r+(1-r)*((1-r)/(1-g)).ln()/ln2
    assert abs(s**3+(1-s**3)*rho-d) < D('1e-45')
    assert D('0.163908') < a-c < D('0.171837')
    assert s*s > d and 0 < c < D('0.0025') and 0 < c*K < r
    assert abs(x*(1-a)-D(1)/3) < D('1e-45')
    assert abs((1-x)*(1-b)*2-D(1)) < D('1e-45')
    A = (1+a-2*c)*L+c*(K+5*(1-r)*J)
    B = (1+b)*L
    # Direct charges from the fractions of points in exactly one and two strips.
    p = (1-(1-4*(a-c)/3).sqrt())/2
    two = 3*(p*p-c)
    one = a-c-two
    assert one > 0 and two > 0
    direct = c*K+(3*p-3*r*c)*J+(1-c)*L+2*(1-r)*c*J+one*(L-J)+two*(L-2*J)
    assert abs(A-direct) < D('1e-45') and A < 1 and B < 1


if __name__ == "__main__":
    signs()
    with localcontext() as ctx:
        ctx.prec = 55
        for j in range(1, 25):
            fields(D(10)**(-j))
    print("24 numerical list and storage checks passed")
