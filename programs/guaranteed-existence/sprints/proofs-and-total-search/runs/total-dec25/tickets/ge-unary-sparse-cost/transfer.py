"""Exact interpolation, terminal and observation checks for transfer.md."""
from fractions import Fraction as F
from itertools import permutations
from math import comb, factorial, prod

from slice import fall, route


def lagrange(xs, t):
    numerator = prod(t-x for x in xs)
    return [numerator/((t-x)*prod(x-y for y in xs if x != y)) for x in xs]


def grid():
    for a, h in [(4, 25), (16, 50), (4096, 10), (4096, 80), (4096, 160)]:
        xs = [j+a*j*j//h for j in range(h+1)]
        assert all((xs[j]-xs[i])*h >= a*(j*j-i*i)
                   for i in range(h) for j in range(i+1, h+1))
        ideal = [j*j for j in range(h+1)]
        for i in range(1, h+1):
            r = prod(F(x, abs(x-ideal[i])) for x in ideal[1:] if x != ideal[i])
            assert r == F(2*factorial(h)**2, factorial(h-i)*factorial(h+i)) <= 2
        for t in (F(-1, 2), F(-1, 8)):
            w = lagrange(xs, t)
            assert sum(w) == 1 and sum(u*x**h for u, x in zip(w, xs)) == t**h
            norm = sum(map(abs, w))
            if a == 4096:
                assert norm**128 <= 2**h
                uniform = sum(map(abs, lagrange([j*(a+1) for j in range(h+1)], t)))
                if h >= 80:
                    assert uniform**128 > 2**h
                print("A, degree, point, quadratic and uniform norms",
                      a, h, t, float(norm), float(uniform))


def atom(m, z, x):
    s = x.bit_count()
    return fall(z, s)*fall(m-z, m-s)/F(factorial(m))


def terminal():
    for n in range(2, 33):
        delta = F(1, 2**n)
        weights = lagrange(list(range(2*n+1)), n+delta)
        assert sum(weights) == 1
        for j, w in enumerate(weights):
            assert w == atom(2*n, n+delta, (1 << j)-1)*comb(2*n, j)
        assert sum(abs(w-int(j == n)) for j, w in enumerate(weights)) <= 8*n*delta
    print("terminal displacement through n = 32")


def cleared():
    # n=2, M=8, L=1. One routing on purpose. Internal sign and output mismatch.
    # For each X compute counts weighted by the sign for outputs with bit 0 on.
    # B_1(x,y)=dot(x,y)-|x||y|/M. Track its numerator using output bit counts.
    n, m = 2, 8
    kinds = []
    for p in permutations(range(m)):
        label = route(p)[-2][1]
        kinds.append((label, p))
    counts = {}
    for a in range(16):
        x = 3+4*a
        c = [0]*(m+1)
        for label, p in kinds:
            if (x >> p[0]) & 1:
                f = 1-2*((x >> label) & 1)
                c[m] += f
                for i, src in enumerate(p):
                    c[i] += f*((x >> src) & 1)
        for b in range(16):
            y = sum(3 << (2*i) for i in range(4) if (b >> i) & 1)
            if b & 1:
                counts[a, b] = (0, 0)
                continue
            numerator = m*sum(c[i] for i in range(m) if (y >> i) & 1)
            numerator -= x.bit_count()*y.bit_count()*c[m]
            counts[a, b] = (F(c[m], factorial(m)), F((m-1)*numerator, factorial(m)))

    def value(z, width):
        u = [atom(width, z-n, a) for a in range(1 << width)]
        v = [atom(4, z/2, b) for b in range(16)]
        return sum(u[a]*v[b]*(lo*z*(m-z)+hi)**2
                   for (a, b), (lo, hi) in counts.items() if a < len(u))

    for width in (3, 4):
        points = list(map(F, range(-11, 4)))
        ys = [value(z, width) for z in points]
        # Degree <= 4L+2(L+k_X)+2(L+k_Y) = 14.
        for target in (F(5), F(9, 2), F(17, 4), F(11), F(-13)):
            weights = lagrange(points, target)
            assert sum(w*y for w, y in zip(weights, ys)) == value(target, width)
        assert value(F(5), width) == sum(
            atom(width, F(3), a)*atom(4, F(5, 2), b)*(15*lo+hi)**2
            for (a, b), (lo, hi) in counts.items() if a < 2**width)
        if width == 3:
            assert all(atom(3, F(3), a) == int(a == 7) for a in range(8))
        print("cleared squared mismatch, left width", width, "at z=4", value(F(4), width))


if __name__ == "__main__":
    grid()
    terminal()
    cleared()
