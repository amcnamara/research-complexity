"""Small fixed-winner controls for the two sections and the word restriction."""

from fractions import Fraction as F
from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def sections():
    # r=1. The negative section is a line with simplex coordinate u.
    # The positive section uses [0,1]^4 embedded by complementary
    # pairs of coordinates, each pair summing to 1/4.
    tests = 0
    corners = list(product(range(2), repeat=4))
    for s, t, a, b, c in product(range(2), repeat=5):
        g = tuple(t-s*t+(s-t)*x for x in (a, b, c))
        for u in (0, 1):
            y = (u, *g)
            assert y in corners
            f = [F(z, 4) for bit in y for z in (bit, 1-bit)]
            assert min(f) >= 0 and sum(f) == 1
            pure = (u-g[0], -u-g[1], -g[2])
            assert pure == (4*(f[0]-f[2]), -4*(f[0]+f[4]), -4*f[6])
            assert all(v >= p for v, p in zip((u, -u, 0), pure, strict=True))
            for i in range(9):
                for j in range(9-i):
                    w = (F(i, 8), F(j, 8), F(8-i-j, 8))
                    h = max(0, w[0]-w[1])
                    coeff = [4*max(0, w[1]-w[0]), 4*h]
                    coeff.extend(v for weight in w for v in (4*weight, 0))
                    assert dot(coeff, f) == h-dot(w, pure)
                    tests += 1
    # Adding (1,0,0) preserves all pure support inequalities but fails
    # domination and the midpoint support inequality.
    wrong = (1, 0, 0)
    negative = ((0, 0, 0), (1, -1, 0))
    pure_support = tuple(max(values) for values in zip(*negative, strict=True))
    assert all(v <= p for v, p in zip(wrong, pure_support, strict=True))
    mid = (F(1, 2), F(1, 2), 0)
    assert dot(mid, wrong) > max(dot(mid, z) for z in negative)
    return tests


def residuals():
    # Two pinned simplex coordinates u,v. A positive column v on
    # the section projects to the negative coordinate u plus a fixed bit,
    # divided by two. Verify the residual determinants for both row orders.
    checks = 0
    for t in (F(1), F(1, 2), F(1, 10**50)):
        for point, bit, flip in product(range(2), repeat=3):
            rows = [(t, 0, t*point), (-t, 2*t, t*bit)]
            if flip:
                rows.reverse()
            (a, b, c), (d, e, f) = rows
            den = a*e-b*d
            u, v = F(point), F(point+bit, 2)
            residuals = []
            for x, y, z in ((-1, 0, 0), (1, 0, 1), (0, -1, 0), (0, 1, 1), *rows):
                num = a*(e*z-f*y)-b*(d*z-f*x)+c*(d*y-e*x)
                assert num/den == z-x*u-y*v >= 0
                residuals.append(num)
                checks += 1
            values = [abs(r) for r in [den, *residuals] if r]
            H = max(2, max(values), 1/min(values))
            assert min(abs(r/den) for r in residuals if r) >= F(1, H*H)
    return checks


def segment():
    count = 0
    for t in (F(1, 2), F(1, 3), F(1, 10**45)):
        for gap in (F(1, 10), F(1, 10**60)):
            z = t*gap
            for col in range(8):
                i, j = (col & 3).bit_count(), (col & 5).bit_count()
                if i == j == 0:
                    raw = (1, 1)
                elif i == 0:
                    raw = (z, z*(1-t))
                elif j == 0:
                    raw = (0, t)
                else:
                    raw = (0, 0)
                for hits, cost in zip((i, j), (raw[0]/z, raw[1]/t), strict=True):
                    assert hits != 0 or cost >= 1
                    assert hits != 1 or cost <= gap
                    count += 1
    return count


if __name__ == "__main__":
    print("mixture entries", sections())
    print("signed residuals", residuals())
    print("two-row convex control entries", segment())
