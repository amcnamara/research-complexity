"""Finite-error checks for translated probes on signed-control menu slices."""

from fractions import Fraction as Q
from itertools import product
from math import isqrt


def affine_patches(m, k):
    # Exhaust mask words and perturb the winning row label at both extremes.
    # Other labels are tested independently at their two extreme values.
    margin = Q(1, 4*k)
    tests = 0
    for mask in product(range(m), repeat=k):
        s = sum(i != 0 for i in mask)
        x0 = x1 = 0
        for a in mask:
            options = [-1]*(m-1)
            if s:
                options[(a or 1)-1] = (2-Q(1, s)) if a else 3
            for bit in (0, 1):
                values = [2*bit, *options]
                chosen = 0 if not s or (bit and a) else (a or 1)
                for j, value in enumerate(values):
                    if chosen != j:
                        assert values[chosen] - value > 2*margin
                if bit:
                    x1 += values[chosen]
                else:
                    x0 += values[chosen]
                tests += m-1
        assert (1+x0 == x1) if s else (1+x0 < x1)
    return tests


def tents():
    # Rational shifts, intentionally crossing the torus seam where the
    # numerator vanishes. C may be small for the one-dimensional test.
    count = 0
    for C in (4, 9, 13, 41):
        Z = Q(2*C, 3)

        def weight(x):
            return max(Q(0), 1-abs((x+2*C) % (4*C)-2*C)/C)**2

        for phase in (Q(0), Q(1, 2), Q(9, 17), Q(1, 1000)):
            xs = [j+phase for j in range(-2*C, 2*C)]
            total = sum(map(weight, xs))
            assert abs(total - Z) <= 2
            for shift in (Q(1, 17), Q(3, 2), Q(-2), Q(-4, 3)):
                delta = abs(shift)/C
                chi = 0
                for x in xs:
                    w = weight(x-shift)
                    v = weight(x)+delta**2
                    assert (w-v)**2 <= 8*delta**2*v
                    chi += w*w/v
                    count += 1
                assert chi <= Z*(1+Q(9, C)+48*delta**2)
    return count


def signed_directions():
    count = 0
    for n in range(1, 6):
        b = isqrt(n-1)+1
        for v in product((-2, 0, 3), repeat=n):
            values = [abs(sum(a*c for a, c in zip(v, signs))) for signs in product((-1, 1), repeat=n)]
            v2 = sum(a*a for a in v)
            assert sum(x*x for x in values) == len(values)*v2
            assert sum(x**4 for x in values) <= len(values)*3*v2*v2
            assert sum(map(abs, v))*b*len(values) <= 4*n*sum(values)
            count += 1
    return count


def costs():
    count = 0
    for m in range(4, 129, 4):
        for k in range(2, m+1):
            for g in {1, m//k}:
                d = g*k*(m-1)
                R = 16*g*(g+1)
                C = 64*d*R
                D = 16*k*k*C
                assert d >= g*g
                assert D <= 2**15*m**4
                # Product weight estimate: exp(x) <= 1/(1-x) for x < 1.
                delta = Q(g*R, C)
                assert d*(Q(9, C)+48*delta**2) < Q(1, 2)
                assert 2*g*(g+1)*8 <= R
                assert k*C + 1 + 2*(1+k*g*R) < Q(D, 4*k)
                count += 1
    return count


def coarse_control():
    gaps = set()
    for row_max in product((Q(-1), Q(1), Q(3, 2), Q(2), Q(15, 4)), repeat=4):
        a = 1+sum(max(0, x) for x in row_max)
        b = sum(max(2, x) for x in row_max)
        gaps.add(max(a, b)-b-Q(1, 2))
    assert min(gaps) == Q(-1, 2) and max(gaps) == Q(1, 2)
    # Every fixed bounded integer grid can be encoded by one measurement.
    # Normalized box with alternative prices in [-1,3] at steps 1/3.
    inputs = list(product(range(-3, 10), repeat=4))
    codes = {sum(x*13**i for i, x in enumerate(word)) for word in inputs}
    assert len(codes) == len(inputs)
    return len(codes)


if __name__ == "__main__":
    print("strict label comparisons:", sum(affine_patches(m, k) for m, k in ((4, 2), (4, 4), (8, 3))))
    print("shifted tent cells:", tents())
    print("signed moment tests:", signed_directions())
    print("scales:", costs())
    print("coarse error endpoints attained, distinct grid codes:", coarse_control())
