"""Stress tests for the local spacing loss and the smooth extension."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, perm, prod

from sampling import kernel, value


def stress(j, denominator):
    # The local lemma works in any real coordinates with a minimum gap.
    # Use a rational arithmetic progression to allow exact cancellation.
    t = [Q(i, denominator) for i in range(j+1)]
    v = [(-1)**(j-i)*comb(j, i) for i in range(j+1)]
    roots = [(x+y)/2 for x, y in zip(t, t[1:])]
    w = [prod(x-b for b in roots) for x in t]
    assert all(a*b > 0 for a, b in zip(v, w))
    assert all(sum(a*x**h for a, x in zip(v, t)) == 0 for h in range(j))
    detected = sum(a*b for a, b in zip(v, w))
    assert detected == Q(factorial(j), denominator**j)
    assert detected >= Q(sum(map(abs, v)), (2*denominator)**j)
    return detected


def interpolation():
    # All sign patterns on a nonuniform rational mesh, including small gaps.
    xs = [Q(i*i, 64) for i in range(8)]
    for signs in product((1, -1), repeat=len(xs)):
        roots = [(x+y)/2 for x, y, a, b in zip(xs, xs[1:], signs, signs[1:])
                 if a != b]
        def f(t):
            return t**8/factorial(8)
        def interp(t):
            return sum(f(b)*prod((t-z)/(b-z) for z in roots if z != b)
                       for b in roots)
        w = [signs[-1]*prod((x-z for z in roots), start=Q(1)) for x in xs]
        assert all(s*z > 0 for s, z in zip(signs, w))
        assert all(abs(f(x)-interp(x))*factorial(len(roots)) <= abs(z)
                   for x, z in zip(xs, w))
        assert abs(sum(s*(f(x)-interp(x)) for s, x in zip(signs, xs))) <= \
            sum(s*z for s, z in zip(signs, w))
    print("local sign and interpolation cases", 2**len(xs))


def polynomial(N, M, k, D):
    # Taylor coefficients in sample size at integer M, before the
    # transition to logarithmic coordinates. Group sets by hit count h.
    a, scale = kernel(k, D)
    d = k*D
    total = [Q(0)]*(d+1)
    missing = Q(0)
    for h, weight in enumerate(a):
        p = [weight]
        for origin, slope, length in ((M, 1, h), (N-M, -1, d-h)):
            for i in range(length):
                p = [(origin-i)*x+slope*y for x, y in zip(p+[0], [0]+p)]
        for i, c in enumerate(p):
            total[i] += Q(c, scale*perm(N, d))
        if h > M:
            assert p[0] == 0
            missing += Q(p[1], scale*perm(N, d))
    return total, missing


def extension():
    N = 72
    cases = changed = 0
    for k, D in product((2, 3), (3, 5, 7)):
        d = k*D
        for M in (k, 2*k, d-1, d+1):
            p, missing = polynomial(N, M, k, D)
            # Agreement at d+1 integer nodes determines this polynomial.
            for b in range(d+1):
                actual = value(N+k+3, b+k+3, k, D)
                assert sum(c*(b-M)**i for i, c in enumerate(p)) == actual
                cases += 1
            changed += missing != 0
    assert changed
    print(f"extension nodes={cases}, first derivatives changed by omitted sets={changed}/24")


if __name__ == "__main__":
    for j in range(1, 11):
        assert stress(j, 10**6) == 10**j * stress(j, 10**7)
    print("spacing powers 1 through 10 verified")
    interpolation()
    extension()
