"""Finite checks of the two earlier omitted-layer constructions."""

from fractions import Fraction
from math import comb


def weighted(v, s, a, w1, w2):
    """Check actual normalized scores with independent positive factors."""
    scores = []
    masses = []
    for sign, own, other in [(1, w1, w2), (-1, w2, w1)]:
        core = 8*s*s*v*v - s**4 - 2*v**4 + sign*16*s*v**3
        z = 1 + 2*a*(2*core+1)
        f = 3*own*z
        k = 1 + 4*(2*v-sign*s)**2
        scores.append(f)
        masses.append(f*k*other)
    if a == 0:
        assert all(f > 0 for f in scores)
        return
    assert min(scores) < 0
    assert 8*sum(max(r, 0) for r in masses) < 3*sum(map(abs, masses))
    u, d = masses if s >= 0 else masses[::-1]
    assert d < 0 and 5*u+3*d < 0
    x = Fraction(abs(s), v)
    e = Fraction(1, 4*v*v)
    delta = Fraction(1+2*a, 4*a*v**4)
    g = (x*x-x+4+e)*(x**4-8*x*x+2-delta)-4*x*(x*x-16*x+4+e)
    assert g >= (101*x*x-73*x+20)/4 > 0
    assert -5*u-3*d == 8*48*w1*w2*a*v**6*g
    if x >= 8:
        assert max(scores) < 0


def increments(r, t, j):
    """The additional signed indices on enlarging a base by t marks."""
    u = 1+comb(r, j)
    v = 1+comb(r+t, j)
    eta = Fraction(v*v-u*u, v*v)
    assert Fraction(1, 2*(r+t)) <= eta <= Fraction(2*j*t, r+t)
    assert v-u == sum(comb(t, i)*comb(r, j-i)
                      for i in range(1, min(j, t)+1))
    return 1


def main():
    count = 0
    for v in range(1, 17):
        for s in range(-2*v*v, 2*v*v+1, 2):
            for a in [0, 1, 4, 121]:
                for w1, w2 in [(1, 1), (3, 3), (1+2*13**8, 1)]:
                    weighted(v, s, a, w1, w2)
                    count += 1
    print("prior signed pairs and weights", count)
    print("new pair fractions", sum(increments(r, t, j)
          for r in range(1, 31) for t in range(1, 16) for j in range(1, r+1)))


if __name__ == "__main__":
    main()
