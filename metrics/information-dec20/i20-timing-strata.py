"""Check public density mixtures, entropy prices and exact gap constants."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import log2


@lru_cache(None)
def entropy(x):
    return 0 if x in (0, 1) else -x*log2(x)-(1-x)*log2(1-x)


@lru_cache(None)
def reverse(q, t, z):
    return entropy(q*t + (1-q)*z) - q*entropy(t) - (1-q)*entropy(z)


def constants():
    assert 3**53 > 2**84
    assert 3**3 < 2**5
    assert Q(18, 2**16) < Q(1, 2**11)
    assert Q(3, 4)+6*Q(1, 2**11) < Q(49, 64) < Q(37, 48)
    assert Q(37, 48)-Q(49, 64) == Q(1, 192)
    assert Q(2**175, 64*2**89) * Q(1, 2**16)**5 == 1


def check_aggregate():
    r = reverse(.5, 1, .5)
    assert abs(r - reverse(.5, .5, 0)) < 1e-14
    # a and c are the respective total masses of requested and
    # unrequested short sites. Both membership totals are one half.
    n = 200
    count = 0
    for i, j in product(range(n//2+1), repeat=2):
        a, c = i/n, j/n
        p = a+c
        if i+j in (0, n):
            continue
        x, y = a/p, (.5-a)/(1-p)
        d = p*(.5-x)
        f = p*(.5+.5*x) + (1-p)*1.5*y
        A, B = p*reverse(x, 1, .5), (1-p)*reverse(y, .5, 0)
        assert abs(f - .75-d) < 1e-12
        assert A+B <= r-(2-log2(3))*d+1e-12
        assert B <= r+1e-12
        if d < 0 and A+B > r+1e-12:
            weight = (A+B-r)/A
            assert f + weight*p*(1-x)/2 <= .75+1e-12
        count += 1
    return count


def check_mixtures():
    # Public density q and 1-q, equal strata. Class mixing weights
    # w0 and w1 are arbitrary on a grid. Jensen is tested for a
    # range of fixed flag kernels, including constant ones.
    count = 0
    for i, j, k in product(range(11), repeat=3):
        q, w, z = i/10, j/10, k/10
        if j+k in (0, 20):
            continue
        p = (w+z)/2
        A = (q*w+(1-q)*z)/(2*p)
        B = (q*(1-w)+(1-q)*(1-z))/(2*(1-p))
        x = (w*(q-A)**2 + z*(1-q-A)**2)/2
        y = ((1-w)*(q-B)**2+(1-z)*(1-q-B)**2)/2
        M = (w*(1-w)+z*(1-z))/2
        g = (entropy(w)+entropy(z))/2
        assert g*g <= 64*M+1e-12
        assert M*(A-B)**2 <= x+y+1e-12
        assert y <= (1-p)*(1-B)+1e-12
        for s, t in product((0, .25, .5, .75, 1), (0, .125, .25, .375, .5)):
            V = x*(1-s)**2+y*(.5-t)**2
            aggregate = p*reverse(A, 1, s)+(1-p)*reverse(B, .5, t)
            public = sum(m*reverse(d, 1, s)+(1-m)*reverse(d, .5, t)
                         for m, d in [(w, q), (z, 1-q)])/2
            assert public + 2*V <= aggregate + 1e-12
            count += 1
    return count


if __name__ == "__main__":
    constants()
    print("Aggregate tables and public mixture/flag tables:",
          check_aggregate(), check_mixtures())
