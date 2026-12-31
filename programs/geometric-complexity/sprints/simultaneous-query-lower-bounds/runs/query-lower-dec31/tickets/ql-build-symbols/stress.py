"""Integer and rational controls for blocks.md, independent of floating point."""

from fractions import Fraction as F
from itertools import product
from math import prod


def contraction():
    # Four cyclic nonlinear address bits. Each input bit occurs twice.
    # Clear denominators in exp(sum D_g) <= exp(2 D) for integer laws.
    cube = tuple(range(16))
    event = tuple(tuple(z for z in cube if (z >> i) & (z >> ((i+1) % 4)) & 1)
                  for i in range(4))
    assert all(len(letter) == 4 for letter in event)
    def verify(weights):
        n = sum(weights)
        pos = [sum(weights[z] for z in letter) for letter in event]
        num = prod(a**a * (n-a)**(n-a) for a in pos)
        den = prod(4**a * 12**(n-a) for a in pos)
        joint = prod(w**w for w in weights)
        assert num * 16**(2*n) <= den * n**(2*n) * joint**2
    for mask in range(1, 1 << 16):
        verify([(mask >> z) & 1 for z in cube])
    for offset in range(33):
        verify([(z*z + z*offset + offset*offset) % 13 for z in cube])
    print("relative entropy inequalities", (1 << 16) - 1 + 33)


def leverage():
    # Two parallel slots on one letter with a very rare, very large multiplier.
    # The second function differs from the first by a tiny nonconstant amount.
    # Compress the word distribution into three atoms without changing the Gram.
    rare = F(1, 2**128)
    p = (F(1, 2), F(1, 2) - rare, rare)
    t = (-1, 1, 1)
    cap = 32 * 2**2 * 2**3
    assert sum(p) == 1
    for bits in (100, 500, 2000):
        f = (1, 1, 2**bits)
        g = tuple(x + F(s, 2**bits) for x, s in zip(f, t))
        def scores(a, b, weights):
            def cov(v, w):
                return sum(c*d*x*y for c, d, x, y in zip(p, weights, v, w))
            aa, ab, bb = cov(a, a), cov(a, b), cov(b, b)
            det = aa*bb - ab*ab
            assert det > 0
            ans = tuple(d*(x*x*bb - 2*x*y*ab + y*y*aa)/det
                        for d, x, y in zip(weights, a, b))
            assert sum(a*b for a, b in zip(ans, p)) == 2
            return ans
        unit = (1, 1, 1)
        assert scores(f, g, unit)[-1] > cap
        w = (1, 1, F(1, 2**(2*bits)))
        assert sum(a*b for a, b in zip(w, p)) > F(1, 2)
        balanced = scores(f, g, w)
        assert balanced == scores(f, t, w)
        assert max(balanced) <= cap
        # If t is replaced by an indicator of just the rare atom, subtraction
        # isolates that atom. A reweighting cannot cap its leverage.
        delta = (0, 0, 1)
        alternate = tuple(x + F(s, 2**bits) for x, s in zip(f, delta))
        assert scores(f, alternate, w)[-1] == 1/rare > cap
    print("rare atom 2^-128, exponents 100, 500, 2000, rank loss control passed")


def cell_control():
    # Test the pointwise diagonal majorization for two surviving modes.
    count = 0
    for a, b, c, d, x, y in product(range(-2, 3), repeat=6):
        left = (a*x+b*y)**2 + (c*x+d*y)**2
        right = 2*((a*a+c*c)*x*x + (b*b+d*d)*y*y)
        assert left <= right
        count += 1
    print("two-mode comparisons", count)


if __name__ == "__main__":
    contraction()
    leverage()
    cell_control()
