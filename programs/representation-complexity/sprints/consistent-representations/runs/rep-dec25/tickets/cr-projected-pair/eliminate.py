"""Symbolic checks for clearing, the union test and graph-only projection."""
from itertools import combinations, product
from math import prod
import sympy as sy


def elementary(values, j):
    return sum(map(prod, combinations(values, j)))


def check_triangular(m):
    # g may have roots, even on the allowed parameter disk.
    p = sy.symbols(f"p1:{m+1}")
    e = sy.symbols(f"s1:{m+1}")
    z = sy.Symbol("z")
    H = sy.expand(prod(1-x for x in p))
    B = sy.Poly(prod(1+2*x+3*x*x+z*x*(1-x) for x in p), z)
    hd, rem, mapping = sy.symmetrize(H, *p, formal=True)
    assert rem == 0 and tuple(x for x, _ in mapping) == e
    coeff = {}
    cleared = {}
    for s in range(m, 0, -1):
        v, rem, _ = sy.symmetrize(B.nth(s), *p, formal=True)
        assert rem == 0
        coeff[s] = v
        diff = sy.Poly(sy.expand(hd*e[s-1]-v), *e)
        c = {k: sy.Integer(0) for k in range(s+1, m+1)}
        for a, value in diff.terms():
            if not value:
                continue
            idx = next(i for i in range(s, m) if a[i] > 0)
            c[idx+1] += value*prod(x**(k-(i == idx))
                                    for i, (x, k) in enumerate(zip(e, a)))
        assert all(sy.Poly(vv, *e).total_degree() <= 2 for vv in c.values())
        # H^(m-s+1) e_s in terms of B_s through B_m
        q = {s: hd**(m-s)}
        for j in range(s+1, m+1):
            q[j] = sy.expand(sum(c[k]*hd**(k-s-1)*cleared[k][j]
                                 for k in range(s+1, j+1)))
        cleared[s] = q
        full = {i: sy.expand(vv*hd**(s-1)) for i, vv in q.items()}
        assert all(sy.Poly(vv, *e).total_degree() <= (m-1)*2 for vv in full.values())
        assert sy.expand(hd**m*e[s-1]-sum(vv*coeff[i] for i, vv in full.items())) == 0
    print("verified squared and linear response with tuple length", m)


def union():
    x, y = sy.symbols("x y")
    a = (x, sy.Rational(1, 2)-x)
    b = (y, -sy.Rational(1, 2)-y)
    z = a+b
    # Separator on the first two elementary functions of a four-tuple
    # when h=1 and both sides have length two.
    e1, e2 = elementary(z, 1), elementary(z, 2)
    test = (1-2*e1+4*e2)*(1-2*e1)
    assert sy.expand(test-4*(prod(a)+prod(b))) == 0
    assert sy.expand(test) != 0
    print("union separator depends only on high elementary variables on the two sum slices")


def control():
    # Height two, threshold four. The two bottom sites are not adjacent.
    p, t, x = sy.symbols("p t x")
    alpha = 0
    for root, a, b in product(range(4), repeat=3):
        if root and root+a+b >= 4:
            continue
        alpha += prod(sy.ff(p, j)/sy.factorial(j) for j in (root, a, b))*t**(root+a+b)
    # x is the score with its nonzero scale absorbed.
    response = sy.Poly(sy.expand(alpha+p*x), p)
    d = response.degree()
    assert d == 6
    for u in [sy.Rational(1, 2), -sy.Rational(1, 2)]:
        both = response * sy.Poly(response.as_expr().subs(p, u-p), p)
        assert sy.expand(both.nth(2*d) - (-1)**d * response.LC()**2) == 0
        assert not both.nth(2*d).has(x)
        # No direct single power of this total exponent is constant.
        assert sy.expand(response.eval(u)).coeff(x) == u
    print("graph-only projection at both signs", "orders", d, 2*d)


if __name__ == "__main__":
    print("SymPy", sy.__version__)
    for m in [2, 3, 4]:
        check_triangular(m)
    union()
    control()
