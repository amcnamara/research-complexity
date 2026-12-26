"""Exact checks of the commuting factors and the two envelopes of the clip."""
from fractions import Fraction as F
from itertools import product, permutations
from math import prod


def bit(t, a, b):
    return ((1+t)*a/2+(1-t)*b/2, (1-t)*a/2+(1+t)*b/2)


def blocks():
    vals = [F(i, 3) for i in range(-3, 4)]
    cases = 0
    for t in product(vals, repeat=3):
        for args in permutations(t):
            a, b = F(1), F(0)
            for v in args:
                a, b = bit(v, a, b)
            assert min(a, b) >= 0 and a+b == 1 and a-b == prod(t)
            cases += 1
    print("exact bit products", cases)


def clip(t):
    return min(F(1), t*t)


def dual():
    cells = list(product(range(2), repeat=2))
    strategies = sorted({tuple(v[i]*v[2+j] for i, j in cells)
                         for v in product((-1, 1), repeat=4)})

    def dot(s, t):
        return sum(a*b for a, b in zip(s, t))

    def bias(t):
        return max(dot(s, t) for s in strategies)

    def check(x, y, v, c, a, mask, p, z, u):
        w = [(pj*aj-uj)*yj-zj*mj*xj
             for pj, aj, uj, yj, zj, mj, xj in zip(p, a, u, y, z, mask, x)]
        # u has constant absolute value, so its y-root mean square is exact.
        assert len(set(map(abs, u))) == 1
        # Here the positive second-moment cap is 9; use 3 instead of sqrt(10).
        rhs = dot(x, mask)-dot(y, [pj*(1+aj**2) for pj, aj in zip(p, a)])
        rhs += dot(x, [zj*zj*mj for zj, mj in zip(z, mask)]) + 6*abs(u[0])+2*c*bias(w)
        lhs = dot(y, [min(1, 2*aj*vj-aj**2) for aj, vj in zip(a, v)])
        lhs -= dot(x, [vj**2 if mj else 1 for mj, vj in zip(mask, v)])
        assert lhs <= rhs
        return rhs

    c = F(2, 3)
    x = [F(0), F(1, 2), F(1, 2), F(0)]
    y = [F(1, 2), F(0), F(0), F(1, 2)]
    zero = [F(0)]*4
    one = [F(1)]*4
    # Primal witness is half the sum of the all-ones and parity strategies.
    v = [c, F(0), F(0), c]
    assert tuple(2*t/c-1 for t in v) in strategies
    assert dot(y, list(map(clip, v)))-dot(x, list(map(clip, v))) == c**2
    assert check(x, y, v, c, v, one, one, zero, zero) == c**2
    checks = 0
    for mask in product((0, 1), repeat=4):
        for a in product((-c, F(0), c), repeat=4):
            assert check(x, x, v, c, a, mask, mask, a, zero) == 0
            assert check(x, y, v, c, a, mask, one, zero, zero) <= c**2
            check(x, y, v, c, a, mask, mask, a, [F(1, 4)*s for s in strategies[3]])
            checks += 3
    print("dual inequalities", checks, "matched parity value", c**2)


if __name__ == "__main__":
    blocks()
    dual()
