"""Budget, removal, and singular prior diagnostics for the minimum theorem."""
from math import log, log2, fsum, sqrt
from fractions import Fraction as Q
from itertools import product
from random import Random


def divergence(p, q):
    return fsum(x*log2(x/y) for x, y in zip(p, q) if x)


def mix(p, channel):
    return tuple(fsum(x*y for x, y in zip(p, col)) for col in zip(*channel))


def info(p, channel):
    m = mix(p, channel)
    return fsum(x*divergence(row, m) for x, row in zip(p, channel) if x)


def removals():
    # Two active, one slack. The first output is constant on active rows.
    # The inactive row can prevent subtraction even below the minimum mass.
    count = 0
    for r in (.125, .25, .5, .75):
        K = [(.5,.5,0.),(.5,0.,.5),(r,(1-r)/2,(1-r)/2)]
        pi = (.5,.5,0.)
        Q0 = mix(pi, K)
        assert abs(info(pi,K)-.5) < 1.e-13
        assert divergence(K[2],Q0) < .5

        def residual(x):
            return [(a-x,b,c) for a,b,c in K]

        def test(x):
            D = residual(x)
            assert abs(info(pi,D)-.5) < 1.e-12
            return divergence(D[2],mix(pi,D))

        l, h = 0., min(r,.5)
        for _ in range(48):
            m = (l+h)/2
            if test(m) > .5:
                h = m
            else:
                l = m
        assert (l < min(r,.5)-1.e-6) == (r == .125 or r == .75)
        assert (r == .25 or r == .5) or test(l+.00001) > .5
        D = residual(l)
        for i in range(65):
            for j in range(65-i):
                assert info((i/64,j/64,(64-i-j)/64),D) <= .5+1.e-11
                count += 1
        print('third mass, removable mass', r, l)
    return count


def stress():
    gen = Random(9843)
    largest = 0
    count = 0
    for i, j in product((4,12,40,80,120), (2,4,16,80)):
        # Tight rows near constant on the unmarked part, extra rare output
        # and an unrestricted slack row. Include absent prior coordinates.
        eps, z = 2.**(-i), 2.**(-j)
        D = ((1-eps,eps,0.), (1.,0.,0.), (.25,0.,.75))
        m = info((.5,.5,0.),D)
        for _ in range(256):
            s = gen.choice((0., z, .1, .5))
            w = gen.choice((0., 1., .5, gen.random()))
            p = ((1-s)*w,(1-s)*(1-w),s)
            q = tuple((1-z)*a + z*b for a,b in zip(p,gen.choice(
                ((0.,1.,0.), (1.,0.,0.), (0.,0.,1.)))))
            t = .5*fsum((x-y)**2/(x+y) for x,y in zip(p,q) if x+y)
            if t < 1.e-24:
                continue
            rhs = (m*sqrt(t)+sqrt(t*(s+t)))*(1+log(1/t))
            ratio = abs(info(q,D)-info(p,D))/rhs
            assert ratio < 10
            largest = max(largest, ratio)
            count += 1
    return count, largest


def scales():
    a, eta = Q(1,2048), Q(1,4096)
    assert 4*a < Q(1,256) and 1-eta-2*a+3*a > 1
    count = 0
    for j in range(1,10001):
        # v=e^power. Compare exponents, without exponentiating e.
        power = Q(j,10000)*(1-eta)
        alpha = (1+power)/2
        assert alpha-power > eta/256
        assert (1-alpha)/64 > eta/256
        count += 1
    assert (512/eta)*(eta/512) > 1-eta
    assert Q(8201,4)-1/a > 2
    return count


if __name__ == '__main__':
    print('residual tests',removals())
    print('singular variations and maximum observed ratio',stress())
    print('rational shell powers',scales())
