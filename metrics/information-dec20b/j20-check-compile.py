"""Hostile controls for Gram trace, common denominators and signed floors."""

from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import product
from math import lcm


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def denominator(rows):
    return lcm(*(x.denominator for row in rows for x in row))


def rotation(s):
    return (1-s*s)/(1+s*s), 2*s/(1+s*s)


def trace_tests():
    count = 0
    for bits in (10, 100, 500):
        tiny = F(1, 2**bits)
        for sign in (-1, 0, 1):
            # A row Gram with an exact tie or a split below machine precision.
            h = sign*tiny
            rows = [[F(1), h, F(0)], [h, F(1), F(0)], [F(0), F(0), F(1)-h*h]]
            gram = [[dot(a, b) for b in rows] for a in rows]
            assert denominator(gram) <= denominator(rows)**2
            d = [gram[i][i] for i in range(3)]
            off2 = sum(gram[i][j]**2 for i in range(3) for j in range(3) if i != j)
            for a, b in product(range(-4, 5), repeat=2):
                x, y = rotation(F(a, 4))
                z, w = rotation(F(b, 4))
                # Columns span a rank-two competitor, no eigenvalue computation.
                u, v = [x, y, F(0)], [-y*z, x*z, w]
                assert dot(u, v) == 0 and dot(u, u) == dot(v, v) == 1
                captured = sum(dot(t, [dot(r, t) for r in gram]) for t in (u, v))
                excess = max(0, captured - sum(sorted(d)[-2:]))
                assert excess**2 <= 2 * off2
                count += 1
    return count


def signed_test(bits):
    # Use a rational unit vector with a negative tiny coordinate and a second
    # true positive on a zero amplitude. A fourth word is impossible.
    delta = F(1, 2**bits)
    x, y = rotation(delta / 4)
    u, v = rotation(delta / 8)
    true_root = [x, y*u, y*v, F(0)]
    f = [x, -y, F(0), F(0)]
    assert dot(f, f) == dot(true_root, true_root) == 1
    assert f[1] + y == 0 and true_root[1] > 0
    assert sum((a-b)**2 for a, b in zip(f, true_root)) <= 4*delta**2
    H = denominator([f])
    c = F(1, 2*H*2**(bits+4))
    g = [a+c for a in f]
    assert min(map(abs, g)) >= c
    Z = dot(g, g)
    P = [a*a for a in true_root]
    Q = [a*a/Z for a in g]
    assert sum(P) == sum(Q) == 1 and min(Q) > 0

    def dec(a):
        return Decimal(a.numerator) / Decimal(a.denominator)

    with localcontext() as ctx:
        ctx.prec = 4*bits + 100
        kl = sum(dec(p)*dec(p/q).ln() for p, q in zip(P, Q) if p)
        limit = 9*dec(delta)**2*(3-2*dec(c).ln())
        assert 0 < kl < limit < 14*dec(delta)-72*dec(delta)**2*dec(c).ln()
        print("b", bits, "KL", f"{kl:.6E}", "bound", f"{limit:.6E}")


def nested():
    # Exact left contraction with changing rotations. Never clear by
    # recursively squaring the previous right-hand Gram denominator.
    x, y, H = F(1), F(0), 1
    for j in range(1, 101):
        c, s = rotation(F(2*j-1, 2**(j+5)))
        H *= denominator([[c, s]])
        x, y = c*x - s*y, s*x + c*y
        assert H % denominator([[x, y]]) == 0 and x*x + y*y == 1
        assert H**2 % denominator([[x*x, x*y], [x*y, y*y]]) == 0
    print("100 rotations, product denominator bits", H.bit_length())


if __name__ == "__main__":
    print("trace checks", trace_tests())
    nested()
    for b in [1, 12, 96, 256]:
        signed_test(b)
