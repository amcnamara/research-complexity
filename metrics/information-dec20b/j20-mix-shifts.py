"""Run python3.13 -B metrics/information-dec20b/j20-mix-shifts.py."""
from fractions import Fraction as Q
from itertools import product
from math import comb, exp, log, prod, sqrt
import numpy as np


def multipliers(d):
    words = np.array(list(product((-1, 1), repeat=d)))
    rows = np.array([words[:, a == 1].prod(axis=1) for a in words
                     if (a == 1).sum() % 2 == 0])
    b = 2**(d-1)
    assert np.array_equal(rows.sum(axis=0), b*(abs(words.sum(axis=1)) == d))
    assert np.array_equal(rows @ rows.T, 2*b*np.eye(b))
    e = int(d % 2 == 0)
    assert b*(b-1)-(b-1-e) == (b-1)**2+e
    return 2*b


def maximal(p):
    size = len(p)
    w = Q(1, size)
    common = [min(w, a) for a in p]
    rest = 1-sum(common)
    return [[common[i]*int(i == j)+((p[i]-common[i])*(w-common[j])/rest if rest else 0)
             for j in range(size)] for i in range(size)]


def coupling():
    # Two successive 3-bit blocks with highly dependent conditional rows.
    words = list(product((-1, 1), repeat=3))
    ids = range(8)
    tested = 0
    for first in words:
        raw = [abs(sum(a*b for a, b in zip(first, w))+1) for w in words]
        p = [Q(x, sum(raw)) for x in raw]
        law = maximal(p)
        assert list(map(sum, law)) == p
        assert list(map(sum, zip(*law))) == [Q(1, 8)]*8
        tv = sum(abs(a-Q(1, 8)) for a in p)/2
        assert sum(law[i][j] for i in ids for j in ids if i != j) == tv
        deficit = sum(float(a)*log(a*8) for a in p if a)
        for bits in range(1, 8):
            h = [prod(w[i] for i in range(3) if bits & 1 << i) for w in words]
            a = sum(h[i]*p[i] for i in ids)
            assert a*a <= 2*deficit
            d = {(i, j): h[i]-h[j]-a for i in ids for j in ids}
            assert sum(law[i][j]*v for (i, j), v in d.items()) == 0
            assert sum(law[i][j]*v*v for (i, j), v in d.items()) <= 4*tv
            tested += 1
    return tested


def even():
    # At d=2 the phase equation cannot distinguish Gaussian translations.
    for d in (2, 4, 6, 8):
        a = 2**(d-1)-1
        t = 1/(a+1)
        residual = abs(np.exp(1j*(a-1)*t)-1)
        if d == 2:
            assert residual == 0
        else:
            assert residual > .6
        for x, y in product(range(-5, 6), repeat=2):
            assert (a*a-1)*x == a*(a*x-y)+(a*y-x)


def profile(n):
    p = np.array([Q(comb(n, i), 2**n) for i in range(n+1)], dtype=float)
    x = (2*np.arange(n+1)-n)/sqrt(n)
    raw = p*np.exp(x-.5)
    pinned = (1-np.exp(-2/sqrt(n)))/(1+np.exp(-2/sqrt(n)))
    assert abs(pinned-np.tanh(1/sqrt(n))) < 1e-14
    q = raw/raw.sum()
    t = p*np.minimum(np.exp(x-.5), exp(3.5))
    t /= t.sum()
    return np.abs(t-p).sum()/2, np.abs(t-q).sum()/2


if __name__ == '__main__':
    print('masks', sum(multipliers(d) for d in range(3, 10)))
    print('fragment couplings', coupling())
    even()
    for n in (16, 64, 256, 1024):
        print('n, TV to uniform and exponential tilt', n, *profile(n))
