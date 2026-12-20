"""Test the two conditional independences and the minimum-total face."""
from fractions import Fraction as Q
from itertools import product
from math import log2


def support():
    # Entries n_{U,A,S} for binary U,A,S, allowing vanishing cells.
    tested = both = distinct = 0
    for x in product(range(5), repeat=8):
        tested += 1
        a,b,c,d,e,f,g,i = x
        if a*d != b*c or e*i != f*g:
            continue  # S and A must be independent given U.
        if a*f != b*e or c*i != d*g:
            continue  # S and U must be independent given A.
        both += 1
        if (a+e)*(d+i) == (b+f)*(c+g):
            continue  # Equal posteriors or one null mark.
        distinct += 1
        assert (a+b)*(c+d) == (e+f)*(g+i) == 0
    return tested, both, distinct


def h(x):
    return -x*log2(x)-(1-x)*log2(1-x) if 0 < x < 1 else 0.


def face():
    count = 0
    for x, y in product(range(1, 32), range(1, 33)):
        rho, t = Q(x,32), Q(y,32)
        w = rho*t
        if 2*w >= 1:
            continue
        z = w/(1-w)
        p = t+(1-t)*z
        assert rho*p+(1-rho)*z == 2*w
        post0 = rho*(1-p)/(1-2*w)
        post1 = rho*p/(2*w)
        assert post0 == (rho-w)/(1-w)
        assert post1 == (1+post0)/2 > post0
        r = h(2*w)-rho*h(p)-(1-rho)*h(z)
        c = rho*(h(t)-p*h(t/p))
        assert abs(r+c+2*w-h(w)) < 1e-12
        assert (c > 1e-12) == (t < 1)
        count += 1
    return count


if __name__ == '__main__':
    print("Tables, both independences, distinct posteriors:", support())
    print("Face cases:", face())
    r = 1-h(1/3)
    print("Half case reverse, forward, early seed:", r, h(.25)-r, h(.25)-.5-r)
