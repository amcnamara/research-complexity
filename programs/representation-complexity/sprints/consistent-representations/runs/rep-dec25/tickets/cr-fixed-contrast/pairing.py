"""Exact small quadrature. All real and imaginary parts are rational."""
from fractions import Fraction as F
from itertools import product
from math import prod


class G:
    def __init__(self, x=0, y=0):
        self.x, self.y = F(x), F(y)

    def __mul__(self, other):
        return G(self.x*other.x-self.y*other.y, self.x*other.y+self.y*other.x)

    def __add__(self, other):
        return G(self.x+other.x, self.y+other.y)


def quadrature():
    # Three orbits with the 4th and 8th real moments set to zero.
    for x, y, weight in [(3, 0, F(26617977, 314811965)),
                         (2, 2, F(61631488, 314811965)),
                         (3, 1, F(1562500, 2171117))]:
        for sign, rot in product([-1, 1], range(4)):
            s = G(x, y*sign)*prod([G(0, 1)]*rot, start=G(1))
            z = G(4*s.x/(x*x+y*y), -4*s.y/(x*x+y*y))
            yield s, z, weight/8


def coordinates(delta):
    for s, z, w in quadrature():
        u, v = G(1), G(1)
        p, q = G(), G()
        for j, sign, imag in product([1, 2], [-1, 1], [False, True]):
            c = G(F(sign*j, 8)) * (G(0, 1) if imag else G(1))
            exponent = z*c
            factor = G(1) + exponent*G(delta)
            value = s.y if imag else s.x
            if (int(value)*sign > 0) and (abs(int(value)) & j):
                p, u = p + exponent, u*factor
            else:
                q, v = q + exponent, v*factor
        assert (p.x, p.y, q.x, q.y) == (F(1, 2), 0, F(-1, 2), 0)
        yield w, u.x, v.x
        yield w, u.y, -v.y


def main():
    for j in range(9):
        val = sum((G(w)*prod([z]*j, start=G(1)) for _, z, w in quadrature()), G())
        assert (val.x, val.y) == (int(j == 0), 0)
    print("quadrature degrees 0 through 8")
    for delta in [F(1, 16), F(1, 2**32)]:
        z = 1+delta
        # Weights for each coordinate are kept outside the radicals.
        rows = list(coordinates(delta))
        n = len(rows)
        assert sum(w*a*b for w, a, b in rows) == 1
        size = sum(w*a*a for w, a, _ in rows)
        correction = 0
        worst = 0
        for (w, a, b), (s, p, q) in product(rows, repeat=2):
            r = (z+size)*b*q-b*p-a*q
            worst = max(worst, (n*r)**2*w*s)
            correction += w*s*r*a*p
        assert 0 < worst < 1 and size+correction == z
        print("coordinates", n, "delta", delta, "max squared scaled entry", float(worst))


if __name__ == "__main__":
    main()
