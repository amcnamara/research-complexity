"""Exact extreme lengths, tied branch modes and posterior tail controls."""
from fractions import Fraction as F
from math import isqrt


def root(x, bits):
    return F(isqrt((x.numerator << (2*bits))//x.denominator), 1 << bits)


def extreme(m):
    r = 10**6*m**4
    t = F(1, r)
    small = F(1, 5*(m-1))
    Z = (1-t**m)/(1-t)
    D = Z*(F(4, 5)+small*((r**m-r)//(r-1)))
    # Solve u²+(2−t/8)u(1−u)/D = 3/5 and h(1−h) = p−z/4.
    bits = int(D*r).bit_length()+30
    k = (2-t/8)/D
    u = (root(k*k+F(12, 5)*(1-k), bits)-k)/(2*(1-k))
    p = u*(1-u)/D
    z = u*u+2*p-F(3, 5)
    h = (1-root(1-4*p+z, bits))/2
    assert F(7, 10) < u < F(4, 5) and 0 < z < t*p/4
    assert 0 < h < F(1, 10) and p-z/2 < h*(1-h) < p
    L = r*((1//(h*t)+1).bit_length()+(2*m).bit_length()+3)+1
    assert L > 8*m and L*t >= (2*m).bit_length()+2
    assert F(1, 1 << (L//r)) <= h*t
    lo = [F(i, 4*m) for i in range(m)]
    hi = [x+(1-x)/h for x in lo]
    floor = [int(x*L) for x in lo+hi[::-1]]
    assert all(a < b for a, b in zip(floor, floor[1:]))
    assert all((1-h)*floor[i]+h*floor[-1-i] <= L for i in range(m))
    assert F(4, 5)*(1-h)**2 > u*u and u*u+2*h*(1-h) > F(3, 5)
    assert 2*p*small > h*(12+20*m+800*m**2)*t
    print(m, "prefix length bits", floor[-1].bit_length(), "L", L)


def posterior():
    # An arbitrary record posterior can be realized at a uniform prior
    # by drawing a random bitwise translate. Exhaust every proposed prefix.
    n = 5
    levels = (0, 1, 3, 5)
    tests = 0
    for weights in ([1]*32, [4, 3, 2, 1]+[0]*28, [8, 4, 4]+[1]*16+[0]*13):
        p = [F(w, sum(weights)) for w in weights]
        for tau in (F(1, 8), F(1, 4), F(1, 2)):
            mass = {(l, j): sum(p[x] for x in range(32) if x >> (n-l) == j)
                    for l in levels for j in range(1 << l)}
            best = [max(l for l in levels if mass[l, x >> (n-l)] >= tau)
                    for x in range(32)]
            assert sum(2**l for l in best)*tau <= (1 << n)*len(levels)
            for l, j in mass:
                assert sum(p[x] for x in range(32)
                           if best[x] < l and x >> (n-l) == j) <= tau
                tests += 1
    print("posterior tests", tests)


def tied():
    count = 0
    for m in range(2, 9):
        for mask in range(1, 1 << m):
            support = [i for i in range(m) if (mask >> i) & 1]
            for mode in support:
                for i in range(m):  # every extreme point of the low distribution
                    good = int(i in support)
                    assert good*(i != mode) <= len(support)-good
                    count += 1
    print("tied designations", count)


if __name__ == "__main__":
    for size in [2, 5, 17, 64, 128]:
        extreme(size)
    posterior()
    tied()
