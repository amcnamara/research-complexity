"""Check both sizes of the nonmarker law and the shifted loss obstruction."""
from fractions import Fraction as F
from math import comb


def share(r):
    e, f = F(1, r-1), 2*r
    m = 4+2*e
    gap = min(m-(2+e)*a+comb(a, 2) -
              (2*(2+e-a)*b-comb(b, 2))/3
              for a in range(f+1) for b in range(f+1-a))
    assert gap == (2-4*e)/3 and gap > F(1, 2)
    return gap


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def instance(r):
    k, f = 3*r, 2*r
    C = 2**(3*k)
    e, epsilon = F(1, r-1), F(1, C**3)
    rare = [F(C*2**i) for i in range(r-1)]
    fillers = [1+F(j, C) for j in range(f)]
    rows = [(1/(1+t*t), t/(1+t*t)) for t in rare+fillers]
    L = 1
    for t in rare+fillers:
        L *= t.numerator**2 + t.denominator**2
    integer = [(int(L*x), int(L*y)) for x, y in rows]
    sums = tuple(map(sum, zip(*integer)))
    total = tuple(F(x, L) for x in sums)
    marker = ((total[0]-1)/(r-2), total[1]/(r-2))
    assert all(F(3, 4) < a < 2 for a in marker)
    assert all(dot(u, u) == u[0] for u in rows)
    assert all(dot((sums[0]-L, sums[1]), u) == dot(u, sums)-dot(u, u) for u in integer)
    # Each stratum in the argument matches its required rows.
    for slots in (r-1, r):
        mass = 0  # numerator with denominator 2*f*(slots-1)*L^2
        for i, t in enumerate(rare):
            row = sum(dot(integer[i], u) for j, u in enumerate(integer[:r-1]) if i != j)
            # All required cross entries are in units 1/(f L^2).
            required = [f*dot(integer[i], u)-(slots-2)*row for u in integer[r-1:]]
            err = max(abs(2*int(t)*x-f*L*L) for x in (min(required), max(required)))
            assert C*err < 16*k*f*L*L
            count = sum(required)
            weights = [(slots-1)*(f-1)*x-(slots-2)*count for x in required]
            assert min(weights)>0 and sum(weights) == (f-slots+1)*count
            mass += 2*count + row*f*(slots-1)
        mass = F(mass, 2*f*(slots-1)*L*L)
        assert mass < F(4*k, C)
        err = max(abs(2*dot(x, y)-1) for x in rows[r-1:] for y in rows[r-1:])
        assert err+2*mass < F(20*k, C)
        assert 58*F(20*k, C) < F(1, comb(slots, 2))
    # Every direction is covered by the two-case analytic bound.
    for b, c in ((1, 1), (1, 0), (1, -1), (C, C+1), (2, 3)):
        w = (b, c)
        value = 0
        for u, t in zip(rows[r-1:r+1], fillers):
            z = dot(w, u)
            reading = (1-e)*(1-epsilon)*dot(marker, w)*z-e*z*(dot(total, w)-z)
            pred = e*t*(t*(c*c-b*b)+(1-t*t)*b*c)/(1+t*t)**2
            assert pred-(1-e)*epsilon*z*dot(marker, w) == reading
            value += abs(reading)
        assert value > F(dot(w, w), 200*r*C)
    assert 48*epsilon < F(1, 100*r*C)
    # Scaling all row coordinates by a common denominator suffices.
    row_scale = (r-2)*C**3*L
    assert all((row_scale*x).denominator == 1 for u in rows+[marker] for x in u)
    assert all((row_scale*x*(1-epsilon)).denominator == 1 for x in marker)
    bits = (8*row_scale**2+31).bit_length()
    assert bits < comb(k, 2)**2
    return bits


if __name__ == "__main__":
    for r in (10, 16, 30, 50):
        print("size, sharing gap, sufficient width", 3*r, share(r), instance(r))
