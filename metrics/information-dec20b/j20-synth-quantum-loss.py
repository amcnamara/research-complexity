"""Rational checks for rank loss, whitening and interval products."""
from fractions import Fraction as F
from itertools import product
from math import prod


def radial(u, v):
    # In a quadrant of the l1 sphere, the cone parameter t is uniform.
    # Integrate 3 t^2 / (u(1-t)+vt)^4 by substitution.
    if u == v:
        return 1/u**4
    j = [(v**(k-3)-u**(k-3))/(k-3) for k in range(3)]
    return 3*(j[2]-2*u*j[1]+u*u*j[0])/(v-u)**3


def check_radii():
    for m in range(1, 513):
        t = F(1, m)
        e, b = 2*t/(1+t*t), (1-t*t)/(1+t*t)
        assert e*e == 1-b*b and 1-b <= e*e <= 2*(1-b)
        for u, v in ((1-e, 1+e), (1+e, 1-e)):
            # T_y = diag(u,v)/2. a_y = 1/2 and b_y/a_y = b.
            assert (u+v)/2 == 1 and u*v == b*b
            if b:
                assert b*b*radial(u, v) == 1/(v*v)
            assert (u*u+v*v)/2 == 1+e*e
    print("signed radial checks", 1022, "singular controls", 2)


def intervals():
    # Time-varying losses. Multiply by an orthogonal signed permutation
    # depending on the outcome. The two normalized matrices need not commute.
    eps = [F(2*m, 1+m*m) for m in [10, 3, 8, 21, 1, 2, 4, 5, 10, 11]]
    count = 0
    for lo in range(len(eps)):
        for hi in range(lo+1, len(eps)+1):
            ee = eps[lo:hi]
            energy = F(0)
            for path in product((-1, 1), repeat=len(ee)):
                a, b = F(3), F(4)
                for e, y in zip(ee, path):
                    a, b = (1+y*e)*a, (1-y*e)*b
                    if y > 0:
                        a, b = -b, a
                energy += a*a + b*b
                count += 1
            assert energy/2**len(ee) == 25*prod(1+e*e for e in ee)
    print("noncommuting interval paths", count)


def pauli():
    # Coordinates in the Hermitian basis I,X,Y,Z. Conjugation by a Pauli
    # negates both other axes. Each projective test contributes two maps.
    for i in range(4):
        x = [F(i == j) for j in range(4)]
        by_projection = [F(0)]*4
        by_unitary = [v/2 for v in x]
        for k in range(1, 4):
            for sign in (-1, 1):
                value = (x[0]+sign*x[k])/6
                by_projection[0] += value
                by_projection[k] += sign*value
            for j in range(4):
                by_unitary[j] += x[j]*(1 if j in (0, k) else -1)/6
        assert by_projection == by_unitary == [x[0], *(u/3 for u in x[1:])]
    print("Pauli basis images", 4)


if __name__ == "__main__":
    check_radii()
    intervals()
    pauli()
