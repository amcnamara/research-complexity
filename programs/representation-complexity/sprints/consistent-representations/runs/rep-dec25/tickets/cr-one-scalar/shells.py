"""Finite two-direction analogue of shells.md. All probabilities are rational."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict


def dot(u, v):
    return sum(a*b for a, b in zip(u, v, strict=True))


def test(p, qroot=100):
    q = qroot*qroot
    coeff = [F(1)]
    for k in range(2, p+1):
        coeff = [a-b/F(q**k) for a, b in zip(coeff+[F(0)], [F(0)]+coeff, strict=True)]
    for k in range(2, p+1):
        assert sum(c*q**(j*k) for j, c in enumerate(coeff)) == 0

    # Two isotropic laws on the radius-two sphere, exact flatness at
    # one probe each. H is the normalized four by four Hadamard matrix.
    h = [tuple(F(i, 2) for i in row) for row in (
        (1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1))]
    a = list(product([-1, 1], repeat=4))
    b = [tuple(dot(u, x) for u in h) for x in a]
    for s in (a, b):
        for i, j in product(range(4), repeat=2):
            assert sum(x[i]*x[j] for x in s) == len(s)*int(i == j)
        assert set(s) == {tuple(-t for t in x) for x in s}
    mass = sum(map(abs, coeff))
    moment = sum(abs(c)*q**j for j, c in enumerate(coeff))
    assert moment-1 < F(1, 5000)
    for sign, u in [(1, (1, 0, 0, 0)), (-1, h[0])]:
        distributions = []
        for tilt in [0, sign]:
            rv = defaultdict(F)
            for j, c in enumerate(coeff):
                for side, orbit in [(1, a), (-1, b)]:
                    weight = (abs(c)+tilt*side*c)/(2*mass*len(orbit))
                    assert weight >= 0
                    for x in orbit:
                        rv[dot(u, x)**2 * q**j*mass/moment] += weight
            assert sum(rv.values()) == sum(r*w for r, w in rv.items()) == 1
            distributions.append(rv)
        for k in range(p+1):
            assert sum(r**k*w for r, w in distributions[0].items()) == sum(
                r**k*w for r, w in distributions[1].items())
        base, tilted = [sum(abs(r-1)*w for r, w in v.items())/2 for v in distributions]
        assert base >= F(3, 16) and tilted < F(1, 200)
    return float(base), float(tilted)


if __name__ == "__main__":
    for k in [2, 4, 8, 16, 32]:
        print(k, test(k))
