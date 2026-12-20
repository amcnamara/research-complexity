"""Exact checks of modular weights in Q(sqrt(2)) and run normalization."""

from fractions import Fraction as F
from itertools import product
from math import gcd


def modulus(b, m):
    v = b
    while v*v <= 2*m:
        v *= b
    return v


def coef(t0, k):
    # g(k) is coefficient times sqrt(2)^(k mod 2).
    t = t0*F(8)**k
    root = (1 if t0 == 1 else 2)*F(2)**((3*k)//2)
    assert root*root*2**(k % 2) == t
    return root*(F(1, 2)-1/t)


def tables(t0, m):
    mods = [modulus(b, m) for b in (2, 3, 5, 7)]
    assert all(p*q > 2*m and gcd(p, q) == 1
               for p, q in product(mods, repeat=2) if p != q)
    pairs = [mods[:2], mods[2:]]
    c = [{(0, 0): (F(1), 0)} for _ in pairs]
    for k in range(-m, m+1):
        if k == 0:
            continue
        keep = [j for j, (p, q) in enumerate(pairs) if k % p and k % q]
        assert len(keep) >= 1 and (len(keep) == 2 or abs(k) >= 3)
        for j in keep:
            p, q = pairs[j]
            key = k % p, k % q
            assert key not in c[j]
            a = F(2, len(keep))*coef(t0, 0)/coef(t0, k)/2**(k % 2)
            c[j][key] = a, k % 2
    for table in c:
        assert sum(a*a*2**b for (i, j), (a, b) in table.items() if i and j) < 1
    return pairs, c


def test(t0, m):
    pairs, c = tables(t0, m)
    g0 = coef(t0, 0)
    for k in range(-4*m, 4*m+1):
        t = t0*F(8)**k
        g = coef(t0, k)
        a = t/4 + 1/t
        assert g*g*2**(k % 2) == a-1
        # Terms in the cross product g(k)*g0*(c_1+c_2).
        delta = [F(0), F(0)]
        for j, (p, q) in enumerate(pairs):
            coeff, parity = c[j].get((k % p, k % q), (F(0), 0))
            degree = k % 2 + parity
            delta[degree % 2] += g*g0*coeff*2**(degree//2)
        if abs(k) <= m:
            assert delta == [F(1, 2), F(0)]
        for sign in [-1, 1]:
            x, z = t, 1/t
            # R, P and completion outputs, summed over sign labels.
            reset = 2*(x+z)
            probe = sum(x+z+2*s*sign for s in (1, -1))
            rest = 64*(x+z) - F(89, 4)*x-10*z-F(17, 8)*x-F(83, 4)*z
            # Low and high T arms with both signs of the T letter.
            arm = [a-F(3, 4)-delta[0], a+F(3, 4)+delta[0]]
            assert all(r >= 0 and r*r >= 2*delta[1]**2 for r in arm)
            if abs(k) <= m:
                assert arm == [a-F(5, 4), a+F(5, 4)]
            jump = F(17, 4)*sum(arm)
            active = 2*(1+8+F(1, 8))*(x+z)
            assert active == 64*F(73, 256)*(x+z)
            assert reset+probe+rest+jump+active == 64*(x+z)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    sizes = list(range(4, 33)) + [64, 119]
    for t0, m in product((1, 4), sizes):
        test(t0, m)
    print(4*sum(2*m+1 for m in sizes), "exact signed splits")
    print(4*sum(8*m+1 for m in sizes), "signed totals including wraparound")
    print(4*len(sizes), "cross Gram bounds")
