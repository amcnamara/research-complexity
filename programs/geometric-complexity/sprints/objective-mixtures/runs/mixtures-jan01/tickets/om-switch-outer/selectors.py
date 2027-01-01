"""Check the digits and moment identities in selectors.md on finite gate fixtures."""
from fractions import Fraction as F
from itertools import product, combinations


def binary(n):
    return list(product((0, 1), repeat=n))


def payment(n):
    powers = [5**i for i in range(n)]
    pairs = list(combinations(range(n), 2))
    allowed = rejected = bad_suffix = 0
    for a in product(range(3), repeat=n):
        f = [int(c != 0) for c in a]
        c = sum(u*l for u, l in zip(a, powers))
        for z in binary(n):
            m = [int(bool(k) and k != 1+b) for k, b in zip(a, z)]
            for t in binary(n):
                v = [r*(1+b) for r, b in zip(t, z)]
                d = [u-k for u, k in zip(v, a)]
                x = sum(l*u for l, u in zip(powers, v))
                single = [l*e*e-y for l, e, y in zip(powers, d, m)]
                cross = [2*powers[i]*powers[j]*(2*d[j]**2+d[j]*d[i])
                         for i, j in pairs]
                assert all(u >= 0 for u in single+cross)
                assert sum(m)+sum(single)+sum(cross) == (x-c)**2
                if sum(m):
                    assert (x-c)**2 >= 1
                    allowed += 1
                if list(t) == f and not sum(m):
                    assert x == c
                    rejected += 1
                if any(k == 0 for k in a) and list(t) == f:
                    bad_suffix += 1
    return allowed, rejected, bad_suffix


def moment(p, w, t):
    l = [5**i*r for i, r in enumerate(t)]
    x = sum(a*(1+b) for a, b in zip(l, p))
    y = sum(a*a*(1+3*b) for a, b in zip(l, p))
    y += sum(2*l[i]*l[j]*(1+p[i]+p[j]+v) for (i, j), v in w.items())
    return x, y


def forced(n):
    # On the inspected set every fixed gate value is binary. The other
    # gates may be fractional, with either endpoint of each pair interval.
    count = 0
    for p in product((F(0), F(1, 3), F(1)), repeat=n):
        for low in (True, False):
            w = {(i, j): max(0, p[i]+p[j]-1) if low else min(p[i], p[j])
                 for i, j in combinations(range(n), 2)}
            for t in binary(n):
                if all(not a or b in (0, 1) for a, b in zip(t, p)):
                    x, y = moment(p, w, t)
                    assert x*x == y and x.denominator == 1
                    count += 1
    return count


def mixed(n):
    data = 0
    for z in binary(n):
        l = [5**i*(1+b) for i, b in enumerate(z)]
        for c in (0, 13, 10**14):
            for i, j in combinations(range(n), 2):
                x = sum(l)-l[i]-l[j]
                def read(u, v):
                    return F((x+u*l[i]+v*l[j]-c)**2)-F(1, 7)
                assert read(1, 1)-read(1, 0)-read(0, 1)+read(0, 0) == 2*l[i]*l[j]
                data += 1
    return data


if __name__ == "__main__":
    counts = [payment(n) for n in range(1, 5)]
    print("allowed, forbidden at own selector, own selector with free gate",
          tuple(map(sum, zip(*counts))))
    print("forced moments", sum(forced(n) for n in range(1, 6)))
    print("mixed differences", mixed(7))
