"""Exact small tests for the adaptive slicing and lattice arguments."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def add(x, y, scale=1):
    return tuple(a+scale*b for a, b in zip(x, y, strict=True))


def cross(a, b):
    return tuple(a[j]*b[k]-a[k]*b[j] for j, k in ((1, 2), (2, 0), (0, 1)))


def spacings():
    """Square the normalized spacings to stay rational."""
    a = (1, 2, 2)
    aa = dot(a, a)

    def observations(x):
        first = dot(a, x)
        b = (1, first, 0) if first % 2 else (0, 1, first+2)
        c = cross(a, b)
        cc = dot(c, c)
        g = gcd(*c)
        assert g > 0 and cc > 0
        # Squared covolumes and squared answer spacings for a, b, c.
        det = (1, aa, F(cc, g*g), 1)
        ell = (F(1, aa), F(aa*g*g, cc), F(cc, g*g))
        for j in range(3):
            assert ell[j]*det[j+1] == det[j]
        assert ell[0]*ell[1]*ell[2] == 1
        return (first, dot(b, x), dot(c, x)), (aa, F(cc, aa), cc), ell

    points = [observations(x) for x in product(range(-2, 3), repeat=3)]
    # For the first difference, projection on earlier axes cancels.
    distinct = {s[1] for _, _, s in points}
    assert len(distinct) > 2
    count = [0, 0, 0]
    for (x, p, sx), (y, q, sy) in combinations(points, 2):
        j = next(j for j in range(3) if x[j] != y[j])
        assert p[j] == q[j] and sx[j] == sy[j]
        assert (x[j]-y[j])**2 >= p[j]*sx[j]
        count[j] += 1
    assert all(count)
    return len(distinct), count


def reflections():
    # One active pivot per three positions. The other four axes are tangent.
    a = (1, 3, 0, 2, 0, 0)
    z = ((1, F(-1, 3), 0, 0, 0, 0), (0, F(-2, 3), 0, 1, 0, 0))
    assert all(dot(a, v) == 0 for v in z)
    choices = list(product((False, True), repeat=2))

    def flip(x, s):
        y = x
        for j in range(2):
            if s[j]:
                y = add(y, z[j], -2*x[3*j])
        return y

    count = off = 0
    for x in product((1, 2, 3), repeat=6):
        orbit = {flip(x, s) for s in choices}
        assert len(orbit) == 4
        for s in choices:
            y = flip(x, s)
            off += any(u.denominator > 1 for u in y)
            assert dot(a, y) == dot(a, x) and flip(y, s) == x
            assert (abs(y[0]), abs(y[3])) == (x[0], x[3])
            for t in choices:
                assert flip(y, t) == flip(x, (s[0] ^ t[0], s[1] ^ t[1]))
                count += 1
    assert off > 0
    return count, off


def minors():
    # Cauchy--Binet and the guard before a pure hit, through two questions.
    axes = list(product(range(-1, 2), repeat=3))
    checked = singular = 0
    for a, b in combinations(axes, 2):
        cc = dot(cross(a, b), cross(a, b))
        if not cc:
            continue
        for mask in ((1, 0, 0), (1, 1, 1)):
            # Two columns of B. Normalizing the question plane divides
            # every squared minor by the squared area cc.
            cols = [(-mask[j], int(j == 1), int(j == 2)) for j in (1, 2)]
            x, y = [[dot(u, col) for col in cols] for u in (a, b)]
            det = x[0]*y[1]-x[1]*y[0]
            gram = dot(x, x)*dot(y, y)-dot(x, y)**2
            assert det**2 == gram
            assert (det == 0) == (dot(cross(a, b), mask) == 0)
            if not det:
                singular += 1
                continue
            # Exact dual norm of the pivot functional on B^T U.
            R = max(abs(F(a[0]*y[1]-b[0]*x[1], det)),
                    abs(F(b[0]*x[0]-a[0]*y[0], det)))
            assert F(det**2, cc) * (3*(R+1))**2 >= 1
            checked += 1
    return checked, singular


def margins():
    count = 0
    for g, k, H, b in product((1, 3, 8), (3, 4, 11), (1, 33, 2**120), (1, 4)):
        d, rho = g*k, F(1, 4)
        R = 16*g*(g+1)
        J = 8*d*g*R
        A = F(1, (2**18)*R*d**4*H)
        eps = A/(2**12*R*d*d*H*J)
        size = factorial(d)*2**(b*d*d)
        Q = 2**14*H*d**5*size/eps
        assert Q.denominator == 1
        delta = d**2*size/Q
        alpha = 8*d*delta/eps
        assert d*alpha <= F(1, 2048)
        assert 2*J*eps < A
        assert rho+4*d*delta+4*J*eps+2*A < F(1, 2)
        assert (1+4*d*A/rho)/(1-d*alpha)**2 < 2
        assert (1+delta/rho)**d*(1+2*d*delta/eps)**g <= 2
        assert 4*d**2*H*delta <= A/(128*R*d*d)
        assert 3*eps/128+5*H*d*delta <= eps/16
        assert 64*H*d*d*A*A <= A/(128*32*R*d*d)
        assert d*(A/(32*R*d*d)+13*H*J*eps) < A/(4*R*d)
        count += 1
    return count


if __name__ == "__main__":
    print("distinct second spacings and separations by depth", spacings())
    print("compositions and off-grid images", reflections())
    print("nonsingular and singular tangent minors", minors())
    print("tube/grid scale cases", margins())
