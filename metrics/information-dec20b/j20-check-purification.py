"""Exact singular-ridge and planar phase tests, plus exponent audit."""

from fractions import Fraction as F
from itertools import product


def singular():
    count = 0
    for bits in (8, 48, 130, 512):
        lam = F(1, 2**bits)
        for slope in (1, 3, 2**(bits//4)):
            h = lam**2
            # A(t)=u u*, u=(1,i*slope*t), z=(0,1).
            # Store the first coordinate of the minimizer divided by i.
            values = []
            for t in (-h, h):
                r = slope*t
                den = 1+lam+r*r
                x, y = r/den, 1-r*r/den
                assert (1+lam)*x-r*y == 0
                assert -r*x+(r*r+lam)*y == lam
                energy = (x-r*y)**2 + lam*(x*x+(y-1)**2)
                assert energy == lam*r*r/den
                assert energy / h**2 <= lam*slope**2
                assert abs(x/t-slope/(1+lam)) <= slope**3*h*h
                # A scalar t^2 instead has an isolated null with large curvature.
                assert lam/(lam+t*t) > F(9, 10)
                values.append(energy)
            assert values[0] == values[1]
            count += 1
    return count


def planar():
    count = 0
    # Coordinates have denominator two, errors expressed in eighths, k=1/2.
    for x, y, a, b, c, d in product(range(-2, 3), repeat=6):
        e = [2*(s*s+t*t)-4 for s, t in ((x, y), (a, b), (c, d))]
        e += [s*s+t*t-4 for s, t in ((x+a, y+b), (a+c, b+d), (x+c, y+d))]
        assert 5*sum(v*v for v in e) >= 16
        count += 1
    return count


def powers():
    T, c = 100000, 2000000
    C = c*(T+4)
    assert -C+(T+1)*c == -3*c
    assert 4*(T+1)-(T+1)*c < 0
    assert 4*T+2+10*(2-T) < -510000
    assert 202000+3*100000+1-c < -99000
    assert -100000+1 < -99000
    assert 4*1000+3*100+100+1 < 5000
    assert 4*100+3*5000-2*100+2 < 16000
    assert 3*100+2*5000-100+1 < 11000
    assert -99000+5000+100+2*30000 < -37
    assert -30000+16000 < -37
    assert 5000+2*(-30000+11000) < 0
    assert -490000+2*(30000+1) < 0
    assert 100-30000+4*50 < 0
    for m in (1, 2, 19, 999):
        N = 6*(T+2)*C*m
        assert N == (C*m)*6*(T+2)
    print("exponent checks passed")


if __name__ == "__main__":
    print("ridge cases", singular())
    print("planar grids", planar())
    powers()
