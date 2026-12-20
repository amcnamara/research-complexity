"""Check transition exponents exactly, and test the independent witness kernel."""
from fractions import Fraction as F
from itertools import product, combinations
from math import sin, pi, cos, fsum


def transitions():
    # Logs are represented as coefficient pairs for (log S, log log S).
    total = 0
    for j in (*range(1, 100), *range(101, 200)):
        g = F(j, 100)
        for h, logh in [(1, 0), (0, 1)]:
            mass = 2*h - 3*logh
            r = -F(mass+3*logh, 2)
            assert h+g*r == (1-g)*h if g < 1 else h+g*r == (g-1)*r
            if g > 1:
                v = max(0, 3-2*g)
                nstar = ((2-v)*h-3*g*logh)/(g-1)
                assert 2*h-g*(nstar+3*logh) == v*h - nstar
                assert F(3, 4)*v < 2-g
                assert (2-v)/(g-1) > 2
                assert 2*g-6 < 0
            assert 2*g-4 < 0
        total += 1
    return total


def multiplier(k, j):
    return 1 - (2*max(0, 1-F(j, 2*k))-max(0, 1-F(j, k)))


def kernel():
    # Uniform discrete circle. Frequency range avoids aliasing of tested modes.
    total = 0
    for k in (2, 7, 16):
        count = 64*k
        angles = [2*pi*i/count for i in range(count)]

        def fejer(m, t):
            return (sin(m*t/2)/sin(t/2))**2/m if t else m

        weights = [int(i == 0)-(2*fejer(2*k, t)-fejer(k, t))/count
                   for i, t in enumerate(angles)]
        assert fsum(map(abs, weights)) <= 4+1e-10
        for j in range(3*k+1):
            val = fsum(w*cos(j*t) for w, t in zip(weights, angles, strict=True))
            exact = multiplier(k, j)
            assert abs(val-exact) < 1e-11 and 0 <= exact <= 1
            if j <= k:
                assert exact == 0
            total += 1
    return total


def replicates():
    count = 0
    for errors in product((-10**18, -1, 0, 1, 17), repeat=5):
        assert sorted(errors)[2]**2 <= sum(abs(x*y) for x, y in combinations(errors, 2))
        count += 1
    return count


if __name__ == "__main__":
    print(transitions(), "exponents,", kernel(), "multipliers,", replicates(), "replicates")
