"""Integer shifts and exact capped comparison for the odd-order test."""
from fractions import Fraction
from itertools import product
from random import Random


def zeta(d):
    feature = {t: tuple(int(t & s == s) for s in range(1, 1 << d))
               for t in range(1 << d)}
    for s in range(1, 1 << d):
        for j in range(1, 1 << d):
            val = sum((-1)**(s.bit_count()-t.bit_count())*feature[t][j-1]
                      for t in feature if t & s == t)
            assert val == int(s == j)
    return feature


def shifts():
    rng = Random(3255)
    d = 5
    phi = zeta(d)
    m = (1 << d)-1
    weight = [s.bit_count() for s in range(1, m+1)]
    mats = [[rng.randint(-3, 3) if w == q else 0 for w in weight] for q in (1, 1, 2, 3)]
    # Weighted degrees 5, 4, 2, 5, 5.
    def F(v):
        x, y, z, t = v
        return x*x*t + x*y*z + z - x*z*z + 2*y**5
    def mul(mat, v):
        return [sum(x*y for x, y in zip(row, v)) for row in mat]
    def add(x, y):
        return [a+b for a, b in zip(x, y)]
    def H(c, g):
        return F(add(c, mul(mats, g))) - F(c) + sum(g)
    signs = [(-1)**(d-t.bit_count()) for t in phi]
    shift_checks = leading = 0
    for _ in range(8):
        c = [rng.randrange(-30, 31) for _ in range(4)]
        g = [rng.randint(-5, 5) for _ in weight]
        h = [rng.randint(-3, 3) for _ in weight]
        for t, step in phi.items():
            other = add(c, mul(mats, step))
            assert H(c, add(step, g)) == H(c, step) + H(other, g)
            shift_checks += 1
        for t in phi:
            v = add(h, phi[t])
            def scaled(b):
                return [x*b**w for x, w in zip(v, weight)]
            # A fifth finite difference divided by 5! extracts the leading term.
            def coeff(a):
                z = [H(a, scaled(i)) for i in range(d+1)]
                for _ in range(d):
                    z = [b-a for a, b in zip(z, z[1:])]
                return z[0]
            assert coeff(c) == coeff([0]*4)
            leading += 1
        delta = sum(s*H(c, p) for s, p in zip(signs, phi.values()))
        if shift_checks == 32:
            original = delta
        assert delta == original
    assert original != 0
    print(f"{m*m} inverse entries, {shift_checks} transports, {leading} leading coefficients")


def capped():
    rng = Random(65431)
    checks = 0
    for _ in range(50):
        a = [2**rng.randint(0, 200) for _ in range(10)]
        b = [2**rng.randint(0, 200) for _ in range(10)]
        p = [Fraction(x, sum(a)) for x in a]
        q = [Fraction(x, sum(b)) for x in b]
        r = [y/x for y, x in zip(q, p)]
        x = [Fraction(2)**rng.randint(-500, 500) for _ in p]
        for m, bound in product((1, 5, 100), (1, 2, 16, 2**200)):
            lhs = sum(u*min(v*w, m) for u, v, w in zip(p, r, x))
            moved = sum(u*min(w, m*bound) for u, w in zip(q, x))
            charge = sum(u*m for u, v in zip(p, r) if v*bound < 1)
            assert lhs <= moved + charge
            checks += 1
    # The starting-law charge cannot generally be replaced by m/bound.
    tiny = Fraction(1, 10**6)
    assert Fraction(1, 2) > tiny*100 + Fraction(1, 100)
    print(f"{checks} capped sums")


if __name__ == "__main__":
    shifts()
    capped()
